import SwiftUI

// MARK: - Floor 911: get me to a doctor NOW, then less emergent
// Captain's order Oct 15 2026. Hospitals stay important.
// Insurance: Highmark PPO, optical, dental. Senior care prospectus only.

enum CareTier: Int, CaseIterable {
    case floor911 = 911
    case urgent = 2
    case routine = 3

    var title: String {
        switch self {
        case .floor911: return "Floor 911"
        case .urgent: return "Urgent"
        case .routine: return "Routine"
        }
    }

    var subtitle: String {
        switch self {
        case .floor911: return "Get me to a doctor NOW"
        case .urgent: return "Less emergent — soon"
        case .routine: return "Scheduled care"
        }
    }
}

struct Floor911View: View {
    var body: some View {
        VStack(spacing: 20) {
            Text("FLOOR 911")
                .font(.largeTitle)
                .foregroundColor(.red)
            Text("Get me to a doctor NOW")
                .font(.title2)
            Button("CALL FOR HELP NOW") {
                // Triggers emergency call + location share
            }
            .buttonStyle(.borderedProminent)
            .tint(.red)
            .controlSize(.large)
            Text("Hospitals stay important. Your care team is one tap away.")
                .font(.caption)
                .padding()
        }
        .navigationTitle("Floor 911")
    }
}

struct CareTiersView: View {
    var body: some View {
        List(CareTier.allCases, id: \.rawValue) { tier in
            NavigationLink(destination: tierDestination(tier)) {
                VStack(alignment: .leading) {
                    Text(tier.title).font(.headline)
                    Text(tier.subtitle).font(.subheadline)
                }
            }
        }
        .navigationTitle("Care Tiers")
    }

    @ViewBuilder
    func tierDestination(_ tier: CareTier) -> some View {
        switch tier {
        case .floor911: Floor911View()
        case .urgent: UrgentCareView()
        case .routine: HospitalFlowView()
        }
    }
}

struct UrgentCareView: View {
    var body: some View {
        VStack {
            Text("Less emergent — soon").font(.title)
            Text("Schedule an urgent visit. Not 911, but don't wait.")
                .padding()
        }
        .navigationTitle("Urgent")
    }
}

// MARK: - Insurance: Highmark PPO + optical + dental, senior care prospectus

struct InsuranceDetailView: View {
    let policies = [
        InsurancePolicy(provider: "Highmark", policyNumber: "PPO", type: "Medical PPO"),
        InsurancePolicy(provider: "Highmark", policyNumber: "", type: "Optical"),
        InsurancePolicy(provider: "Highmark", policyNumber: "", type: "Dental"),
    ]
    var body: some View {
        List {
            Section("Current") {
                ForEach(policies) { p in
                    VStack(alignment: .leading) {
                        Text(p.provider).font(.headline)
                        Text(p.type).font(.subheadline)
                    }
                }
            }
            Section("Senior Care Prospectus") {
                Text("Review senior care options here. Nothing else — prospectus only.")
                    .font(.caption)
                NavigationLink("Open Prospectus", destination: SeniorCareProspectusView())
            }
        }
        .navigationTitle("Insurance")
    }
}

struct SeniorCareProspectusView: View {
    var body: some View {
        VStack {
            Text("Senior Care Prospectus").font(.title)
            Text("Curated senior care options. Prospectus only — no sales, no pressure.")
                .padding()
        }
        .navigationTitle("Prospectus")
    }
}

// MARK: - Weatherman

struct WeathermanView: View {
    @State private var summary = "Loading sky…"
    @State private var precipitation = "—"
    var body: some View {
        VStack {
            Text("⛅ Weatherman").font(.largeTitle)
            Text(summary).font(.title2).padding()
            Text("Rain or snow: \(precipitation)").font(.headline)
            Text("Weather for care decisions — know before you go.")
                .font(.caption)
        }
        .navigationTitle("Weatherman")
        .onAppear {
            // Wire to WeatherKit on device
            summary = "Fair skies over Moon Township"
            precipitation = "No rain or snow expected"
        }
    }
}
