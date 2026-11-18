import SwiftUI

// Database hub: links to the new database and its mirror, and shows
// mirror/backup status. Status is a placeholder — wire it to Robert's
// backend health endpoint (see refreshStatus).
struct DatabaseView: View {
    @EnvironmentObject private var auth: AuthState

    // TODO(Robert): point these at your real database and mirror URLs.
    private let databaseURL = URL(string: "https://example.com/database")!
    private let mirrorURL = URL(string: "https://example.com/database/mirror")!

    @State private var mirrorStatus: MirrorStatus = .unknown
    @State private var isChecking = false

    var body: some View {
        List {
            Section("Database") {
                Link(destination: databaseURL) {
                    Label("Open Database", systemImage: "cylinder.fill")
                }
                Link(destination: mirrorURL) {
                    Label("Open Mirror", systemImage: "arrow.triangle.2.circlepath")
                }
            }

            Section("Mirror & Backup") {
                HStack {
                    Text("Mirror status")
                    Spacer()
                    Text(mirrorStatus.label)
                        .foregroundStyle(mirrorStatus.color)
                }
                Button {
                    Task { await refreshStatus() }
                } label: {
                    if isChecking {
                        ProgressView()
                    } else {
                        Text("Check Status")
                    }
                }
                .disabled(isChecking)
            }

            Section("Session") {
                Text("Signed in as \(auth.username)")
                    .foregroundStyle(.secondary)
                Button("Sign Out", role: .destructive) {
                    auth.signOut()
                }
            }
        }
        .navigationTitle("Database")
    }

    // TODO(Robert): replace with a real call to your backend health
    // endpoint that reports mirror/backup state, then map the response
    // onto MirrorStatus.
    private func refreshStatus() async {
        isChecking = true
        defer { isChecking = false }
        try? await Task.sleep(nanoseconds: 500_000_000)
        mirrorStatus = .unknown
    }
}

// Mirror/backup health states.
enum MirrorStatus {
    case healthy, degraded, unknown

    var label: String {
        switch self {
        case .healthy: return "Healthy"
        case .degraded: return "Degraded"
        case .unknown: return "Unknown"
        }
    }

    var color: Color {
        switch self {
        case .healthy: return .green
        case .degraded: return .orange
        case .unknown: return .secondary
        }
    }
}
