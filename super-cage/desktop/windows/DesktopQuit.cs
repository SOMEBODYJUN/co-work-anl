using System.Text.Json;

namespace Cage.Windows;

// A failed WebView, an interrupted initial load and a disconnected gateway
// cannot drive the normal workbench stop dialog. Keep this path entirely
// local. A stop is approved for one displayed VM and one controller snapshot.
internal static class DesktopQuit
{
    internal enum Decision { Stay, KeepRunning, Stopped }

    public static async Task<Decision> Ask(Form owner, CancellationToken lifetime)
    {
        string failure = "";
        while (!lifetime.IsCancellationRequested)
        {
            var page = new TaskDialogPage {
                Caption = "退出 Codex Cage", AllowCancel = true,
            };
            var cancel = TaskDialogButton.Cancel;
            var retry = new TaskDialogCommandLinkButton("重新检查本机环境");
            var keep = new TaskDialogCommandLinkButton("仅退出桌面应用", "保留仍在运行的环境和任务。");
            var stops = new Dictionary<TaskDialogButton, JsonElement>();
            string title = owner.Text;
            try
            {
                owner.UseWaitCursor = true;
                owner.Text = "正在检查本机环境…";
                var (exit, data) = await Backend.Json(["desktop-quit", "--json"], lifetime, TimeSpan.FromSeconds(15));
                if (exit != 0) throw new IOException(data.Text("message"));
                var lines = new List<string>();
                foreach (var target in data.EnumerateArray())
                {
                    var name = target.Text("name");
                    if (!target.GetProperty("known").GetBoolean() || target.GetProperty("busy").GetBoolean()
                        || target.Text("controller_id") == "")
                    {
                        var reason = target.Text("message");
                        lines.Add(name + "：" + (reason.Length != 0 ? reason : "无法确认环境状态，请重新连接。"));
                        continue;
                    }
                    var stop = new TaskDialogCommandLinkButton("停止“" + name.Replace("&", "&&") + "”并退出",
                        "此环境的终端任务会结束。项目和登录资料保留，其他环境继续运行。");
                    stops.Add(stop, target);
                    page.Buttons.Add(stop);
                }
                if (stops.Count + lines.Count == 0 && failure.Length == 0) return Decision.KeepRunning;
                page.Text = string.Join("\n", lines);
                if (lines.Count > 0 || failure.Length != 0) page.Buttons.Add(retry);
            }
            catch (Exception error)
            {
                if (lifetime.IsCancellationRequested) return Decision.Stay;
                page.Text = "暂时无法核对本机状态。请重新检查，或返回工作台重试连接。\n" + error.Message;
                page.Buttons.Add(retry);
            }
            finally
            {
                if (!owner.IsDisposed) { owner.UseWaitCursor = false; owner.Text = title; }
            }
            if (lifetime.IsCancellationRequested) return Decision.Stay;
            page.Heading = failure.Length != 0 ? "未能确认停止，请重试或返回工作台" : "退出前请先保存工作";
            if (failure.Length != 0) page.Text = failure + "\n" + page.Text;
            page.Buttons.Add(keep);
            page.Buttons.Add(cancel);
            page.DefaultButton = cancel;
            var choice = TaskDialog.ShowDialog(owner, page);
            if (choice == keep) return Decision.KeepRunning;
            if (choice == retry) { failure = ""; continue; }
            if (!stops.TryGetValue(choice, out var selected)) return Decision.Stay;

            var progress = new TaskDialogPage {
                Caption = "退出 Codex Cage", Heading = "正在停止“" + selected.Text("name") + "”…",
                Text = "确认环境和本机控制进程都已停止后自动退出。取消自动退出只保留窗口，停止操作会继续。",
                Buttons = { new TaskDialogButton("取消自动退出") }, AllowCancel = true,
                ProgressBar = new(TaskDialogProgressBarState.Marquee),
            };
            bool completed = false;
            failure = "";
            progress.Created += async (_, _) => {
                try
                {
                    var (exit, data) = await Backend.Json(["desktop-quit", "--json", "--stop",
                        selected.Text("id"), selected.Text("controller_id")], lifetime);
                    if (exit != 0 || data.Text("status") != "stopped")
                        throw new IOException(data.Text("message") is { Length: > 0 } reason ? reason : "未收到停止确认。");
                    completed = true;
                }
                catch (Exception error) { failure = error.Message; }
                progress.BoundDialog?.Close();
            };
            TaskDialog.ShowDialog(owner, progress);
            if (completed) return Decision.Stopped;
            if (failure.Length == 0) return Decision.Stay;
        }
        return Decision.Stay;
    }
}
