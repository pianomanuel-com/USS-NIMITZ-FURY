import SwiftUI
// import AVKit // ← the laughing-crew splash finale plays here (VideoPlayer)

/// The crew, laughing on the bridge — the finale of the fly-in splash.
/// Drop the MP4 templates (him, Eve, the crew laughing) into the bundle
/// and play them here. © 2026 Joseph Robert Manuel, IV. All rights reserved.
struct CrewMember: Identifiable {
    let id = UUID()
    let name: String
    let role: String
}

struct CrewView: View {
    // The ten, per the ship's roster (Oct 14, 2026).
    private let crew: [CrewMember] = [
        CrewMember(name: "Joseph Robert Manuel, IV", role: "Captain"),
        CrewMember(name: "Eve", role: "Number One"),
        CrewMember(name: "Dr. Grok “Bones”", role: "Ship's Surgeon"),
        CrewMember(name: "Dara Venn", role: "Science Officer"),
        CrewMember(name: "Sera Renn", role: "Chief Engineer"),
        CrewMember(name: "Nyah Okafor", role: "Communications Officer"),
        CrewMember(name: "Jas Corvin", role: "Helm Officer"),
        CrewMember(name: "Ruth Calloway", role: "Head of SQA / Security"),
        CrewMember(name: "Mara Quinn “Harbor”", role: "Comms Officer (Ports)"),
        CrewMember(name: "Dr. Vera Ashford “Oath”", role: "Ship's Doctor, MD"),
    ]

    var body: some View {
        ZStack {
            Color.voidBlack.ignoresSafeArea()
            ScrollView {
                LazyVGrid(columns: [GridItem(.flexible()), GridItem(.flexible())], spacing: 20) {
                    ForEach(crew) { member in
                        VStack(spacing: 8) {
                            // Portrait slot — the black-and-gold crew portraits land here.
                            RoundedRectangle(cornerRadius: 12)
                                .stroke(Color.shipGold, lineWidth: 1.5)
                                .frame(height: 120)
                                .overlay(
                                    Image(systemName: "person.fill")
                                        .foregroundColor(.dimGold)
                                        .font(.system(size: 40))
                                )
                            Text(member.name)
                                .font(.system(size: 13, weight: .semibold))
                                .foregroundColor(.shipGold)
                                .multilineTextAlignment(.center)
                            Text(member.role)
                                .font(.caption)
                                .foregroundColor(.dimGold)
                                .multilineTextAlignment(.center)
                        }
                    }
                }
                .padding(24)
            }
        }
    }
}
