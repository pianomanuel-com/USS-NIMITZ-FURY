import SwiftUI

// MARK: - Bridge: central command, all decks link through here

struct BridgeView: View {
    var body: some View {
        NavigationStack {
            List {
                Section("Command") {
                    NavigationLink("Ship Hail (All Hands)", destination: HailView())
                    NavigationLink("Decks", destination: DeckListView())
                    NavigationLink("Governance — Three to Agree", destination: GovernanceView())
                }
                Section("Outside") {
                    NavigationLink("Phone Calls", destination: OutsideCallListView())
                    NavigationLink("Safety Triggers", destination: SafetyTriggerListView())
                    NavigationLink("Maps & Geotags", destination: GeoTagListView())
                }
                Section("Care") {
                    NavigationLink("Health (iPhone Data)", destination: HealthDashboardView())
                    NavigationLink("Hospital & Insurance", destination: HospitalFlowView())
                }
                Section("Finance") {
                    NavigationLink("Financial Plan", destination: FinancialPlanView())
                    NavigationLink("Carpool Fund", destination: CarpoolFundView())
                    NavigationLink("Financial Advisor", destination: FinancialAdvisorView())
                }
            }
            .navigationTitle("Bridge")
        }
    }
}

// MARK: - Hail (ship-wide)

struct HailView: View {
    @State private var hails: [HailMessage] = []
    var body: some View {
        List(hails) { hail in
            VStack(alignment: .leading) {
                Text(hail.title).font(.headline)
                Text(hail.body).font(.subheadline)
                Text(hail.priority.rawValue.capitalized).font(.caption)
            }
        }
        .navigationTitle("Ship Hail")
    }
}

// MARK: - Decks

struct DeckListView: View {
    let decks: [Deck] = [
        Deck(name: "Bridge", level: 1, description: "Command"),
        Deck(name: "Comms", level: 2, description: "Communications"),
        Deck(name: "Sickbay", level: 3, description: "Medical"),
        Deck(name: "Engineering", level: 4, description: "Systems"),
        Deck(name: "Science", level: 5, description: "Research"),
        Deck(name: "Security", level: 6, description: "Protection"),
    ]
    var body: some View {
        List(decks) { deck in
            NavigationLink(deck.name, destination: DeckDetailView(deck: deck))
        }
        .navigationTitle("Decks")
    }
}

struct DeckDetailView: View {
    let deck: Deck
    var body: some View {
        VStack {
            Text(deck.name).font(.largeTitle)
            Text("Level \(deck.level)").font(.title2)
            Text(deck.description).padding()
        }
        .navigationTitle(deck.name)
    }
}

// MARK: - Governance

struct GovernanceView: View {
    @State private var decisions: [Decision] = []
    var body: some View {
        VStack {
            Text(GovernanceRule.ruleText)
                .font(.headline)
                .padding()
            Text("Required approvals: \(GovernanceRule.requiredApprovals)")
                .font(.subheadline)
            List(decisions) { d in
                VStack(alignment: .leading) {
                    Text(d.title).font(.headline)
                    Text("\(d.approvals.count)/\(GovernanceRule.requiredApprovals) approvals")
                        .font(.caption)
                }
            }
        }
        .navigationTitle("Governance")
    }
}
