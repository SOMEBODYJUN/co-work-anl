package workbench

import (
	"context"
	"errors"
	"os"
	"path/filepath"
)

// The native window can still reach an existing local controller when its
// WebView or desktop gateway is unavailable. Never connect or launch a VM to
// answer a quit request. Use the same profile inventory as the VM selector.
type DesktopQuitTarget struct {
	ID   string `json:"id"`
	Name string `json:"name"`
	DesktopLocalStatus
}

func DesktopQuitTargets(ctx context.Context, config string) ([]DesktopQuitTarget, error) {
	exe, err := os.Executable()
	if err != nil {
		return nil, err
	}
	vms, err := newLocalVMStore(filepath.Dir(config), exe).list()
	if err != nil {
		return nil, err
	}
	targets := []DesktopQuitTarget{}
	for _, vm := range vms {
		if err := ctx.Err(); err != nil {
			return nil, err
		}
		st, err := NewDesktopLocalController(vm.Config, exe).Status(ctx)
		if err != nil {
			return nil, err
		}
		if !st.Known || st.Running || st.LiveTerminals != 0 || st.Busy {
			targets = append(targets, DesktopQuitTarget{ID: vm.ID, Name: vm.Name, DesktopLocalStatus: st})
		}
	}
	return targets, nil
}

func StopDesktopQuitTarget(ctx context.Context, config, id, controllerID string) error {
	if (id != defaultLocalVMID && !validLocalVMID(id)) || controllerID == "" {
		return errors.New("请重新确认要停止的本机环境")
	}
	exe, err := os.Executable()
	if err != nil {
		return err
	}
	vm, err := newLocalVMStore(filepath.Dir(config), exe).find(id)
	if err != nil {
		return err
	}
	return stopConfirmedLocal(ctx, NewDesktopLocalController(vm.Config, exe), controllerID)
}
