// Backport xtermjs/xterm.js#6200 to the ESM bundle shipped in 6.0.0.
// A modifier alone must preserve the gate used to deduplicate IME input.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";

const packageRoot = new URL("../node_modules/@xterm/xterm/", import.meta.url);
const manifest = JSON.parse(readFileSync(new URL("package.json", packageRoot), "utf8"));
const source = readFileSync(new URL(manifest.module, packageRoot), "utf8");
const original = "_keyDown(e){if(this._keyDownHandled=!1,this._keyDownSeen=!0,";
const directInput = 'e.inputType==="insertText"';
if (manifest.version !== "6.0.0" || source.split(original).length !== 2 || source.split(directInput).length !== 2) {
  throw new Error("Review the xterm IME backport when updating @xterm/xterm (upstream #6200)");
}

const replacement = `_keyDown(e){
  this._keyDownHandled = false;
  if (![16, 17, 18, 91, 92, 93, 224].includes(e.keyCode) && e.key !== "Meta") {
    this._keyDownSeen = true;
  }
  if (`;
// Some dictation services replace a selection without a keydown or preedit.
// Keep these edits inside xterm's existing keyCode 229 / keypress gate so its
// deferred textarea reader and the input callback cannot send the same edit.
const dictation = `(${directInput} ||
  ((e.inputType === "insertReplacementText" || e.inputType === "insertFromDictation") &&
    !e.isComposing && !this._compositionHelper.isComposing &&
    this.textarea === this.textarea.ownerDocument.activeElement))`;
const generated = new URL("../.generated/", import.meta.url);
mkdirSync(generated, { recursive: true });
writeFileSync(new URL("xterm.mjs", generated),
  source.replace(original, replacement).replace(directInput, dictation).replace("//# sourceMappingURL=xterm.mjs.map", ""));
