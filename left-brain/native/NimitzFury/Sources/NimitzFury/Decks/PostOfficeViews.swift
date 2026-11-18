import SwiftUI

// MARK: - Post Office: every digital asset, managed. iOS Swift.
// Captain's order Oct 15 2026.

enum AssetKind: String, CaseIterable, Codable {
    case document, photo, audio, video, archive, other
}

struct DigitalAsset: Identifiable, Codable {
    let id: UUID
    var name: String
    var kind: AssetKind
    var sizeBytes: Int64
    var location: String
    var tags: [String]
    var addedAt: Date

    init(name: String, kind: AssetKind, sizeBytes: Int64 = 0, location: String = "", tags: [String] = []) {
        self.id = UUID()
        self.name = name
        self.kind = kind
        self.sizeBytes = sizeBytes
        self.location = location
        self.tags = tags
        self.addedAt = Date()
    }

    var sizeDisplay: String {
        let mb = Double(sizeBytes) / 1_048_576
        if mb >= 1024 { return String(format: "%.1f GB", mb / 1024) }
        return String(format: "%.1f MB", mb)
    }
}

struct PostalItem: Identifiable, Codable {
    let id: UUID
    var label: String
    var tracking: String
    var status: PostalStatus
    var receivedAt: Date

    init(label: String, tracking: String = "", status: PostalStatus = .inTransit) {
        self.id = UUID()
        self.label = label
        self.tracking = tracking
        self.status = status
        self.receivedAt = Date()
    }
}

enum PostalStatus: String, Codable {
    case inTransit = "In transit"
    case delivered = "Delivered"
    case held = "Held"
}

// MARK: - Views

struct PostOfficeView: View {
    var body: some View {
        List {
            Section("Mail") {
                NavigationLink("Incoming & Packages", destination: PostalItemsView())
            }
            Section("Digital Assets") {
                NavigationLink("Every Asset, Managed", destination: DigitalAssetLibraryView())
                NavigationLink("By Kind", destination: AssetKindsView())
            }
        }
        .navigationTitle("Post Office")
    }
}

struct PostalItemsView: View {
    @State private var items: [PostalItem] = []
    var body: some View {
        List(items) { item in
            VStack(alignment: .leading) {
                Text(item.label).font(.headline)
                Text(item.status.rawValue).font(.caption)
                if !item.tracking.isEmpty { Text(item.tracking).font(.caption) }
            }
        }
        .navigationTitle("Mail & Packages")
    }
}

struct DigitalAssetLibraryView: View {
    @State private var assets: [DigitalAsset] = []
    @State private var search = ""
    var filtered: [DigitalAsset] {
        if search.isEmpty { return assets }
        return assets.filter { $0.name.localizedCaseInsensitiveContains(search) }
    }
    var body: some View {
        List(filtered) { asset in
            VStack(alignment: .leading) {
                Text(asset.name).font(.headline)
                Text("\(asset.kind.rawValue.capitalized) · \(asset.sizeDisplay)").font(.caption)
                if !asset.tags.isEmpty {
                    Text(asset.tags.joined(separator: ", ")).font(.caption)
                }
            }
        }
        .searchable(text: $search)
        .navigationTitle("Digital Assets")
    }
}

struct AssetKindsView: View {
    var body: some View {
        List(AssetKind.allCases, id: \.rawValue) { kind in
            NavigationLink(kind.rawValue.capitalized, destination: AssetKindDetailView(kind: kind))
        }
        .navigationTitle("By Kind")
    }
}

struct AssetKindDetailView: View {
    let kind: AssetKind
    var body: some View {
        Text("All \(kind.rawValue) assets live here.")
            .navigationTitle(kind.rawValue.capitalized)
    }
}
