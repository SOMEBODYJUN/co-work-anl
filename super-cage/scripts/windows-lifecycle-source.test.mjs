import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const program = fs.readFileSync('desktop/windows/Program.cs', 'utf8');
const mainWindow = fs.readFileSync('desktop/windows/MainWindow.cs', 'utf8');
const nativeInput = fs.readFileSync('desktop/windows/NativeInput.cs', 'utf8');

test('Windows desktop owns one controller across sessions and forwards lifecycle events', () => {
  assert.ok(program.includes('new Mutex(true, @"Global\\Cage-"'));
  assert.match(program, /SystemEvents\.SessionEnding \+= sessionEnding/);
  assert.match(program, /SystemEvents\.SessionSwitch \+= sessionSwitch/);
  assert.match(program, /SystemEvents\.PowerModeChanged \+= powerMode/);
  assert.match(program, /SessionSwitchReason\.SessionLock/);
  assert.match(program, /PowerModes\.Suspend/);
  assert.match(program, /SystemEvents\.SessionEnding -= sessionEnding/);
});

test('lifecycle transitions release native input before shutdown handoff', () => {
  assert.match(mainWindow, /HandleHostLifecycle\(string reason, bool terminate\)/);
  assert.match(mainWindow, /nativeInput\.ResetForHostLifecycle\(\)/);
  assert.match(mainWindow, /cage-host-lifecycle/);
  assert.match(mainWindow, /Action\("quit"\)/);
  assert.match(nativeInput, /ResetForHostLifecycle\(\)/);
});
