import SwiftUI

// MARK: - Comms: phone calls to the outside + safety triggers

struct OutsideCallListView: View {
    @State private var calls: [OutsideCall] = []
    var body: some View {
        List(calls) { call in
            VStack(alignment: .leading) {
                Text(call.contactName).font(.headline)
                Text(call.phoneNumber).font(.subheadline)
                if call.safetyTriggerFired {
                    Text("Safety trigger fired").font(.caption).foregroundColor(.red)
                }
            }
        }
        .navigationTitle("Outside Calls")
    }
}

struct SafetyTriggerListView: View {
    @State private var triggers: [SafetyTrigger] = [
        SafetyTrigger(name: "No answer × 3", condition: "Three unanswered calls in a row", action: "Alert emergency contact"),
        SafetyTrigger(name: "SOS keyword", condition: "Keyword spoken during call", action: "Dispatch help + share location"),
        SafetyTrigger(name: "Fall detected", condition: "iPhone fall detection", action: "Auto-call emergency contact"),
    ]
    var body: some View {
        List($triggers) { $trigger in
            VStack(alignment: .leading) {
                Toggle(trigger.name, isOn: $trigger.isEnabled)
                Text(trigger.condition).font(.caption)
                Text("→ \(trigger.action)").font(.caption)
            }
        }
        .navigationTitle("Safety Triggers")
    }
}

// MARK: - Health: iPhone real-time data, hospital flow, insurance

struct HealthDashboardView: View {
    @State private var readings: [HealthReading] = []
    var body: some View {
        List {
            Section("iPhone Real-Time Data") {
                if readings.isEmpty {
                    Text("Connect iPhone Health to stream live readings.")
                        .font(.caption)
                }
                ForEach(readings) { r in
                    HStack {
                        Text(r.type)
                        Spacer()
                        Text("\(r.value, specifier: "%.1f") \(r.unit)")
                    }
                }
            }
            Section("Ask / Offering") {
                Text("Your health data is yours. Share what you choose, when you choose — an offering, never an extraction.")
                    .font(.caption)
            }
        }
        .navigationTitle("Health")
    }
}

struct HospitalFlowView: View {
    @State private var visits: [HospitalVisit] = []
    @State private var policies: [InsurancePolicy] = []
    var body: some View {
        List {
            Section("Hospital Visits") {
                ForEach(visits) { v in
                    VStack(alignment: .leading) {
                        Text(v.facility).font(.headline)
                        Text(v.reason).font(.subheadline)
                    }
                }
            }
            Section("Insurance") {
                ForEach(policies) { p in
                    VStack(alignment: .leading) {
                        Text(p.provider).font(.headline)
                        Text("\(p.type) — \(p.policyNumber)").font(.caption)
                    }
                }
            }
        }
        .navigationTitle("Hospital & Insurance")
    }
}

// MARK: - Finance: plan, carpool fund, advisor

struct FinancialPlanView: View {
    @State private var plans: [FinancialPlan] = []
    var body: some View {
        List(plans) { plan in
            VStack(alignment: .leading) {
                Text(plan.title).font(.headline)
                Text(plan.details).font(.subheadline)
            }
        }
        .navigationTitle("Financial Plan")
    }
}

struct CarpoolFundView: View {
    @State private var fund = CarpoolFund(name: "Ship Carpool Fund")
    var body: some View {
        List {
            Section("Balance") {
                Text("$\(fund.balance, specifier: "%.2f")").font(.largeTitle)
            }
            Section("Contributions") {
                ForEach(fund.contributions) { c in
                    HStack {
                        Text(c.contributor)
                        Spacer()
                        Text("$\(c.amount, specifier: "%.2f")")
                    }
                }
            }
            Section("Rides") {
                Text("Uber/Lyft-style ride pooling for the crew. Real rides, real drivers — no fake listings.")
                    .font(.caption)
            }
        }
        .navigationTitle("Carpool Fund")
    }
}

struct FinancialAdvisorView: View {
    @State private var advisor: FinancialAdvisor?
    var body: some View {
        VStack {
            if let advisor = advisor {
                Text(advisor.name).font(.title)
                Text(advisor.firm).font(.headline)
                Text(advisor.contactInfo).font(.subheadline)
                Text(advisor.isVerifiedReal ? "Verified real" : "Unverified — verify before trusting")
                    .font(.caption)
            } else {
                Text("No financial advisor assigned yet.")
                Text("Must be a real, verifiable human advisor — no online fake stuff.")
                    .font(.caption)
                    .padding()
            }
        }
        .navigationTitle("Financial Advisor")
    }
}

// MARK: - Maps: geotags + Apple Maps

struct GeoTagListView: View {
    @State private var tags: [GeoTag] = []
    var body: some View {
        List(tags) { tag in
            VStack(alignment: .leading) {
                Text(tag.label).font(.headline)
                Text("\(tag.latitude), \(tag.longitude)").font(.caption)
                if !tag.notes.isEmpty { Text(tag.notes).font(.caption) }
            }
        }
        .navigationTitle("Geotags")
        .toolbar {
            Text("Opens in Apple Maps").font(.caption)
        }
    }
}
