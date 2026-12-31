import SwiftUI
import AppKit

let zh = Locale.preferredLanguages.first?.hasPrefix("zh") == true
func tr(_ english: String, _ chinese: String) -> String { zh ? chinese : english }

struct Dashboard: View {
    @State private var folder = URL(fileURLWithPath: ProcessInfo.processInfo.environment["CODEX_HOME"] ?? NSHomeDirectory()+"/.codex").appendingPathComponent("sessions", isDirectory: true)
    @State private var busy = false
    @State private var status = tr("Ready · Last 366 days", "准备就绪 · 最近 366 天")
    @State private var ready = false
    let report = URL(fileURLWithPath: NSHomeDirectory()+"/.codex-lens/report.html")

    var body: some View {
        VStack(alignment: .leading, spacing: 18) {
            Label("Codex Lens", systemImage: "chart.bar.xaxis").font(.largeTitle.bold())
            Text(tr("Offline analysis · Your logs stay on this Mac.", "离线分析 · 日志只在这台 Mac 上处理。")).foregroundColor(.secondary)
            HStack {
                Text(folder.path).truncationMode(.middle).lineLimit(1).help(folder.path)
                Spacer()
                Button(tr("Choose folder…","选择目录…")) {
                    let picker = NSOpenPanel()
                    picker.canChooseDirectories = true
                    picker.canChooseFiles = false
                    picker.showsHiddenFiles = true
                    picker.message = tr("Select sessions, containing year folders.", "请选择包含年份子目录的 sessions 文件夹。")
                    if picker.runModal() == .OK, let url = picker.url {
                        folder = url
                        ready = false
                        status = tr("Ready to scan","可以开始扫描")
                    }
                }.disabled(busy)
            }.padding(12).background(Color.secondary.opacity(0.08)).cornerRadius(10)
            HStack {
                if busy { ProgressView().controlSize(.small) }
                Text(status).textSelection(.enabled).fixedSize(horizontal:false,vertical:true)
            }.frame(minHeight:44)
            HStack {
                Button(tr("Reveal report","在 Finder 中查看")) {
                    NSWorkspace.shared.activateFileViewerSelecting([report])
                }.disabled(!ready)
                Spacer()
                Button(tr("Open report","打开报告")) { openReport() }.disabled(!ready)
                Button(tr("Scan & open","扫描并打开"),action:scan).keyboardShortcut(.defaultAction).disabled(busy)
            }
        }.padding(28).frame(width:540)
    }

    func openReport() {
        var parts = URLComponents(url: report, resolvingAgainstBaseURL:false)
        if zh { parts?.fragment = "zh" }
        if !NSWorkspace.shared.open(parts?.url ?? report) {
            status = tr("Open report.html in Finder.", "请从 Finder 打开 report.html。")
        }
    }

    func scan() {
        ready = false
        guard FileManager.default.isReadableFile(atPath:folder.path) else {
            status = tr("Select a readable sessions folder. Hidden folders are shown.", "找不到可读的 sessions 目录，请点「选择目录」，隐藏文件夹已显示。")
            return
        }
        let task = Process(), pipe = Pipe()
        task.executableURL = Bundle.main.bundleURL.appendingPathComponent("Contents/MacOS/CodexLens")
        task.arguments = ["--root",folder.path,"--no-open","--summary-json"]
        task.standardOutput = pipe
        task.standardError = FileHandle.nullDevice
        busy = true
        status = tr("Scanning locally…","正在本机扫描…")
        task.terminationHandler = { process in
            let data = pipe.fileHandleForReading.readDataToEndOfFile()
            let stats = try? JSONDecoder().decode([String:Int].self,from:data)
            DispatchQueue.main.async {
                busy = false
                guard process.terminationStatus == 0, let stats = stats, let count = stats["sessions"] else {
                    status = tr("Scan failed. Check folder permissions and disk space.", "扫描失败，请检查文件夹权限和磁盘空间。")
                    return
                }
                let skip = stats["skipped"] ?? 0, empty = stats["empty"] ?? 0, bad = stats["malformed"] ?? 0
                let detail = tr("\(count) sessions · \(skip) skipped · \(empty) without counters · \(bad) invalid records","\(count) 个会话 · 跳过 \(skip) 个 · 无计数 \(empty) 个 · 异常记录 \(bad) 条")
                status = detail
                if count == 0 {
                    status += tr("\nCheck sessions/YYYY/MM/DD for logs from the last 366 days.","\n请确认 sessions/年/月/日 下有最近 366 天的日志。")
                    return
                }
                ready = true
                openReport()
            }
        }
        do { try task.run() } catch {
            busy = false
            status = tr("Scanner unavailable. Extract the complete app again.","扫描器无法启动，请重新解压完整应用。")
        }
    }
}

@main struct LensApp: App {
    var body: some Scene {
        WindowGroup { Dashboard() }.windowResizability(.contentSize)
    }
}
