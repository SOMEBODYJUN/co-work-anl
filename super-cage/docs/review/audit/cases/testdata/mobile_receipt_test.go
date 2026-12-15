package workbench

import (
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"net/http/httptest"
	"os"
	"path/filepath"
	"testing"
)

func TestAuditMobileReceipt(t *testing.T) {
	for _, lost := range []bool{false, true} {
		id := "F-07.server-control"
		if lost {
			id = "F-07.server"
		}
		t.Run(id, func(t *testing.T) {
			s, project := mobileFileProject(t)
			t.Cleanup(s.mobileUploads.close)
			payload := []byte("月报\nsubtotal,30\n")
			digest := sha256.Sum256(payload)
			name := "月报.csv"
			start := map[string]any{"project": project, "name": name, "size": len(payload)}
			upload := startUpload(t, s, start, 200)
			postFiles(t, s, "upload/chunk", map[string]any{"id": upload, "offset": 0, "data": payload}, 200)
			finish := map[string]any{"id": upload, "sha256": hex.EncodeToString(digest[:])}
			receipt := postFiles(t, s, "upload/finish", finish, 200)
			state := map[string]any{"initial_status": receipt.Code, "original_receipt_delivered": !lost}
			if lost {
				// Discard the first response at the fixture boundary. Retain the
				// same operation ID when simulating cancellation and retry.
				post := func(path string, input map[string]any) *httptest.ResponseRecorder {
					t.Helper()
					data, err := json.Marshal(input)
					if err != nil {
						t.Fatal(err)
					}
					return request(s, "POST", "/api/mobile/files/upload/"+path, s.origin, string(data), true)
				}
				state["abort_status"] = post("abort", map[string]any{"id": upload}).Code
				receipt = post("finish", finish)
				if receipt.Code != 200 {
					state["same_name_retry_status"] = post("start", start).Code
				}
			}
			state["receipt_status"] = receipt.Code
			var acknowledged struct{ Path string }
			if receipt.Code == 200 {
				if err := json.Unmarshal(receipt.Body.Bytes(), &acknowledged); err != nil {
					t.Fatal(err)
				}
			}
			disk, readError := os.ReadFile(filepath.Join(project, name))
			if readError != nil && !errors.Is(readError, os.ErrNotExist) {
				t.Fatal(readError)
			}
			entries, err := os.ReadDir(project)
			if err != nil {
				t.Fatal(err)
			}
			state["entries"] = len(entries)
			state["actual_bytes"] = len(disk)
			state["file_exists"] = readError == nil
			observedDigest := sha256.Sum256(disk)
			state["actual_sha256"] = hex.EncodeToString(observedDigest[:])
			state["expected_sha256"] = hex.EncodeToString(digest[:])
			state["receipt_path"] = acknowledged.Path
			status := "PASS"
			if receipt.Code != 200 || acknowledged.Path != name || len(entries) != 1 || readError != nil || observedDigest != digest {
				status = "FAIL"
			}
			row, err := json.Marshal(map[string]any{
				"id": id, "status": status, "evidence_level": "E3",
				"expected": "One byte-identical committed file and a receipt for the same operation",
				"observed": state,
			})
			if err != nil {
				t.Fatal(err)
			}
			t.Logf("AUDIT %s", row)
			if status == "FAIL" {
				t.Fail()
			}
		})
	}
}
