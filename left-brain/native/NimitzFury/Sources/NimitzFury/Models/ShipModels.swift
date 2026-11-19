import Foundation

// MARK: - Governance: Three to Agree
// Standing rule (Captain, Oct 15 2026): all major decisions need three to agree.

struct GovernanceRule {
    static let requiredApprovals = 3
    static let ruleText = "All major decisions need three to agree."
}

struct Decision: Identifiable, Codable {
    let id: UUID
    var title: String
    var description: String
    var proposedBy: String
    var approvals: [Approval]
    var status: DecisionStatus
    var createdAt: Date

    var isApproved: Bool { approvals.count >= GovernanceRule.requiredApprovals }

    init(title: String, description: String, proposedBy: String) {
        self.id = UUID()
        self.title = title
        self.description = description
        self.proposedBy = proposedBy
        self.approvals = []
        self.status = .pending
        self.createdAt = Date()
    }
}

struct Approval: Identifiable, Codable {
    let id: UUID
    var approverName: String
    var approvedAt: Date

    init(approverName: String) {
        self.id = UUID()
        self.approverName = approverName
        self.approvedAt = Date()
    }
}

enum DecisionStatus: String, Codable {
    case pending, approved, rejected
}

// MARK: - Ship Models

struct Deck: Identifiable, Codable {
    let id: UUID
    var name: String
    var level: Int
    var description: String

    init(name: String, level: Int, description: String = "") {
        self.id = UUID()
        self.name = name
        self.level = level
        self.description = description
    }
}

struct HailMessage: Identifiable, Codable {
    let id: UUID
    var title: String
    var body: String
    var priority: HailPriority
    var sentAt: Date
    var sentBy: String

    init(title: String, body: String, priority: HailPriority = .routine, sentBy: String) {
        self.id = UUID()
        self.title = title
        self.body = body
        self.priority = priority
        self.sentAt = Date()
        self.sentBy = sentBy
    }
}

enum HailPriority: String, Codable {
    case routine, urgent, emergency
}

// MARK: - Comms / Phone

struct OutsideCall: Identifiable, Codable {
    let id: UUID
    var contactName: String
    var phoneNumber: String
    var calledAt: Date
    var duration: TimeInterval?
    var notes: String
    var safetyTriggerFired: Bool

    init(contactName: String, phoneNumber: String, notes: String = "") {
        self.id = UUID()
        self.contactName = contactName
        self.phoneNumber = phoneNumber
        self.calledAt = Date()
        self.notes = notes
        self.safetyTriggerFired = false
    }
}

struct SafetyTrigger: Identifiable, Codable {
    let id: UUID
    var name: String
    var condition: String
    var action: String
    var isEnabled: Bool

    init(name: String, condition: String, action: String) {
        self.id = UUID()
        self.name = name
        self.condition = condition
        self.action = action
        self.isEnabled = true
    }
}

// MARK: - Health

struct HealthReading: Identifiable, Codable {
    let id: UUID
    var type: String
    var value: Double
    var unit: String
    var recordedAt: Date

    init(type: String, value: Double, unit: String) {
        self.id = UUID()
        self.type = type
        self.value = value
        self.unit = unit
        self.recordedAt = Date()
    }
}

struct HospitalVisit: Identifiable, Codable {
    let id: UUID
    var facility: String
    var date: Date
    var reason: String
    var insuranceClaimId: String?

    init(facility: String, date: Date = Date(), reason: String) {
        self.id = UUID()
        self.facility = facility
        self.date = date
        self.reason = reason
    }
}

struct InsurancePolicy: Identifiable, Codable {
    let id: UUID
    var provider: String
    var policyNumber: String
    var type: String

    init(provider: String, policyNumber: String, type: String) {
        self.id = UUID()
        self.provider = provider
        self.policyNumber = policyNumber
        self.type = type
    }
}

// MARK: - Finance

struct FinancialPlan: Identifiable, Codable {
    let id: UUID
    var title: String
    var details: String
    var targetDate: Date?

    init(title: String, details: String) {
        self.id = UUID()
        self.title = title
        self.details = details
    }
}

struct CarpoolFund: Identifiable, Codable {
    let id: UUID
    var name: String
    var balance: Double
    var contributions: [FundContribution]

    init(name: String) {
        self.id = UUID()
        self.name = name
        self.balance = 0
        self.contributions = []
    }
}

struct FundContribution: Identifiable, Codable {
    let id: UUID
    var contributor: String
    var amount: Double
    var date: Date

    init(contributor: String, amount: Double) {
        self.id = UUID()
        self.contributor = contributor
        self.amount = amount
        self.date = Date()
    }
}

struct FinancialAdvisor: Identifiable, Codable {
    let id: UUID
    var name: String
    var firm: String
    var contactInfo: String
    var isVerifiedReal: Bool

    init(name: String, firm: String, contactInfo: String) {
        self.id = UUID()
        self.name = name
        self.firm = firm
        self.contactInfo = contactInfo
        self.isVerifiedReal = false
    }
}

// MARK: - Maps

struct GeoTag: Identifiable, Codable {
    let id: UUID
    var latitude: Double
    var longitude: Double
    var label: String
    var notes: String
    var createdAt: Date

    init(latitude: Double, longitude: Double, label: String, notes: String = "") {
        self.id = UUID()
        self.latitude = latitude
        self.longitude = longitude
        self.label = label
        self.notes = notes
        self.createdAt = Date()
    }
}
