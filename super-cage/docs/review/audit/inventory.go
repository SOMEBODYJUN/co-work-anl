// Command inventory reads tracked Go sources from a Git revision without loading the product.
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"go/ast"
	"go/format"
	"go/parser"
	"go/token"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"strconv"
	"strings"
)

type symbol struct {
	File string `json:"file"`
	Line int    `json:"line"`
	End  int    `json:"end_line"`
	Name string `json:"name"`
}

type route struct {
	File       string   `json:"file"`
	Line       int      `json:"line"`
	Owner      string   `json:"owner"`
	Expression string   `json:"expression"`
	Pattern    string   `json:"pattern,omitempty"`
	Handler    string   `json:"handler"`
	Conditions []string `json:"conditions,omitempty"`
}

type file struct {
	Path  string `json:"path"`
	Class string `json:"class"`
}

type manifest struct {
	Revision     string   `json:"revision"`
	Files        []file   `json:"files"`
	GoFunctions  []symbol `json:"go_functions"`
	Routes       []route  `json:"workbench_registrations"`
	RouteTargets int      `json:"distinct_resolved_patterns"`
	WinActions   []symbol `json:"windows_webview2_actions"`
}

func git(args ...string) ([]byte, error) {
	cmd := exec.Command("git", args...)
	cmd.Stderr = os.Stderr
	return cmd.Output()
}

func classify(path string) string {
	switch {
	case strings.HasPrefix(path, "super-cage/third_party/"), strings.HasPrefix(path, "super-cage/ui/vendor/"):
		return "bundled_dependency"
	case strings.HasPrefix(path, "super-cage/patches/"):
		return "patch"
	case strings.HasPrefix(path, "super-cage/docs/review/"):
		return "audit"
	case strings.HasPrefix(path, "super-cage/docs/"):
		return "documentation"
	case strings.HasPrefix(path, "super-cage/tests/"), strings.HasSuffix(path, "_test.go"):
		return "test"
	default:
		return "product_or_build"
	}
}

func display(fset *token.FileSet, node ast.Node) string {
	var out bytes.Buffer
	if err := format.Node(&out, fset, node); err != nil {
		panic(err)
	}
	return out.String()
}

func resolve(expr ast.Expr, constants map[string]ast.Expr, depth int) (string, bool) {
	if depth > 20 {
		return "", false
	}
	switch value := expr.(type) {
	case *ast.BasicLit:
		if value.Kind == token.STRING {
			decoded, err := strconv.Unquote(value.Value)
			return decoded, err == nil
		}
	case *ast.Ident:
		return resolve(constants[value.Name], constants, depth+1)
	case *ast.BinaryExpr:
		if value.Op == token.ADD {
			left, leftOK := resolve(value.X, constants, depth+1)
			right, rightOK := resolve(value.Y, constants, depth+1)
			return left + right, leftOK && rightOK
		}
	}
	return "", false
}

func routes(fset *token.FileSet, path, owner string, fn *ast.FuncDecl, constants map[string]ast.Expr) []route {
	var results []route
	var parents []ast.Node
	ast.Inspect(fn, func(node ast.Node) bool {
		if node == nil {
			parents = parents[:len(parents)-1]
			return true
		}
		call, ok := node.(*ast.CallExpr)
		if ok && len(call.Args) == 2 {
			selector, ok := call.Fun.(*ast.SelectorExpr)
			if ok && (selector.Sel.Name == "Handle" || selector.Sel.Name == "HandleFunc") {
				entry := route{File: path, Line: fset.Position(call.Pos()).Line, Owner: owner,
					Expression: display(fset, call.Args[0])}
				entry.Pattern, _ = resolve(call.Args[0], constants, 0)
				if _, inline := call.Args[1].(*ast.FuncLit); inline {
					entry.Handler = "inline function"
				} else {
					entry.Handler = display(fset, call.Args[1])
				}
				for _, parent := range parents {
					branch, ok := parent.(*ast.IfStmt)
					if !ok {
						continue
					}
					condition := display(fset, branch.Cond)
					switch {
					case call.Pos() > branch.Body.Pos() && call.End() <= branch.Body.End():
						entry.Conditions = append(entry.Conditions, condition)
					case branch.Else != nil && call.Pos() >= branch.Else.Pos():
						entry.Conditions = append(entry.Conditions, "!("+condition+")")
					}
				}
				results = append(results, entry)
			}
		}
		parents = append(parents, node)
		return true
	})
	return results
}

// The Windows bridge uses a single switch in MainWindow.Receive. Match labels
// at that switch level to avoid counting nested dispatch and other handlers.
func windowsActions(revision string) ([]symbol, error) {
	const path = "super-cage/desktop/windows/MainWindow.cs"
	blob, err := git("show", revision+":"+path)
	if err != nil {
		return nil, err
	}
	start := "switch (request.Text(\"action\"))"
	label := regexp.MustCompile(`^([ \t]+)case "([a-zA-Z0-9]+)":`)
	var results []symbol
	var indent string
	found, closed := false, false
	for index, line := range strings.Split(string(blob), "\n") {
		if strings.TrimSpace(line) == start {
			if found {
				return nil, fmt.Errorf("multiple Windows bridge switches in %s", path)
			}
			found = true
			indent = line[:strings.Index(line, start)]
			continue
		}
		if !found || closed {
			continue
		}
		if line == indent+"}" {
			closed = true
			continue
		}
		if parts := label.FindStringSubmatch(line); len(parts) != 0 && parts[1] == indent+"    " {
			results = append(results, symbol{path, index + 1, index + 1, parts[2]})
		}
	}
	if !closed || len(results) == 0 {
		return nil, fmt.Errorf("could not extract Windows bridge actions in %s", path)
	}
	return results, nil
}

func load(ref string) (manifest, error) {
	revision, err := git("rev-parse", "--verify", ref+"^{commit}")
	if err != nil {
		return manifest{}, err
	}
	result := manifest{Revision: strings.TrimSpace(string(revision))}
	tracked, err := git("ls-tree", "-r", "--name-only", "-z", result.Revision, "--", "super-cage", ".github/workflows")
	if err != nil {
		return manifest{}, err
	}

	fset := token.NewFileSet()
	parsed := map[string]*ast.File{}
	constants := map[string]ast.Expr{}
	// Use one Git process for all Go blobs and keep output in Git's path order.
	batch := exec.Command("git", "cat-file", "--batch")
	var request strings.Builder
	for _, path := range strings.Split(strings.TrimSuffix(string(tracked), "\x00"), "\x00") {
		if path == "" {
			continue
		}
		class := classify(path)
		result.Files = append(result.Files, file{Path: path, Class: class})
		if strings.HasSuffix(path, ".go") && !strings.HasSuffix(path, "_test.go") && class == "product_or_build" {
			if strings.Contains(path, "\n") {
				return manifest{}, fmt.Errorf("unsupported newline in Go path %q", path)
			}
			fmt.Fprintf(&request, "%s:%s\n", result.Revision, path)
		}
	}
	batch.Stdin = strings.NewReader(request.String())
	batch.Stderr = os.Stderr
	output, err := batch.Output()
	if err != nil {
		return manifest{}, err
	}
	reader := bytes.NewBuffer(output)
	for _, spec := range strings.Split(strings.TrimSuffix(request.String(), "\n"), "\n") {
		if spec == "" {
			continue
		}
		path := strings.TrimPrefix(spec, result.Revision+":")
		header, err := reader.ReadString('\n')
		var object, kind string
		var size int
		if err != nil {
			return manifest{}, fmt.Errorf("read Git header for %s: %w", path, err)
		}
		if _, err := fmt.Sscan(header, &object, &kind, &size); err != nil || kind != "blob" || size < 0 {
			return manifest{}, fmt.Errorf("unexpected Git header for %s: %q", path, header)
		}
		blob := make([]byte, size)
		if _, err := io.ReadFull(reader, blob); err != nil {
			return manifest{}, fmt.Errorf("read Git blob for %s: %w", path, err)
		}
		if separator, err := reader.ReadByte(); err != nil || separator != '\n' {
			return manifest{}, fmt.Errorf("missing Git separator after %s", path)
		}
		unit, err := parser.ParseFile(fset, path, blob, parser.SkipObjectResolution)
		if err != nil {
			return manifest{}, err
		}
		parsed[path] = unit
		if filepath.ToSlash(filepath.Dir(path)) != "super-cage/internal/workbench" {
			continue
		}
		for _, decl := range unit.Decls {
			group, ok := decl.(*ast.GenDecl)
			if !ok || group.Tok != token.CONST {
				continue
			}
			for _, spec := range group.Specs {
				value := spec.(*ast.ValueSpec)
				for i, expr := range value.Values {
					constants[value.Names[i].Name] = expr
				}
			}
		}
	}
	patterns := map[string]bool{}
	for _, entry := range result.Files {
		unit := parsed[entry.Path]
		if unit == nil {
			continue
		}
		for _, decl := range unit.Decls {
			fn, ok := decl.(*ast.FuncDecl)
			if !ok {
				continue
			}
			name := fn.Name.Name
			if fn.Recv != nil {
				name = display(fset, fn.Recv.List[0].Type) + "." + name
			}
			result.GoFunctions = append(result.GoFunctions, symbol{entry.Path, fset.Position(fn.Pos()).Line, fset.Position(fn.End()).Line, name})
			if filepath.ToSlash(filepath.Dir(entry.Path)) != "super-cage/internal/workbench" {
				continue
			}
			for _, registration := range routes(fset, entry.Path, name, fn, constants) {
				result.Routes = append(result.Routes, registration)
				if registration.Pattern != "" {
					patterns[registration.Pattern] = true
				}
			}
		}
	}
	result.RouteTargets = len(patterns)
	result.WinActions, err = windowsActions(result.Revision)
	return result, err
}

func main() {
	if len(os.Args) != 2 || strings.HasPrefix(os.Args[1], "-") {
		fmt.Fprintln(os.Stderr, "usage: go run super-cage/docs/review/audit/inventory.go <revision>")
		os.Exit(2)
	}
	result, err := load(os.Args[1])
	if err == nil {
		output := json.NewEncoder(os.Stdout)
		output.SetIndent("", "  ")
		err = output.Encode(result)
	}
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
}
