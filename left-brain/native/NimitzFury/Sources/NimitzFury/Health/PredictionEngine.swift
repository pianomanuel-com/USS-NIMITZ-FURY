import Foundation

// MARK: - Prediction: the future, so the patient doesn't have to.
// Captain's order Oct 15 2026. The heart of the patient-centered ship.
// The patient should never have to hold tomorrow in their head.
// The ship holds it for them.

// MARK: - What the ship predicts

enum PredictionDomain: String, CaseIterable {
    case medication = "Medication"
    case appointment = "Appointment"
    case routine = "Daily routine"
    case safety = "Safety"
    case weather = "Weather"
    case rest = "Rest"
}

struct Prediction: Identifiable {
    let id: UUID
    var domain: PredictionDomain
    var title: String
    var detail: String
    var predictedFor: Date
    var confidence: Confidence
    var actionNeeded: String?

    enum Confidence: String {
        case gentle = "Gentle nudge"
        case firm = "Be ready"
        case urgent = "Act now"
    }

    init(domain: PredictionDomain, title: String, detail: String, predictedFor: Date, confidence: Confidence, actionNeeded: String? = nil) {
        self.id = UUID()
        self.domain = domain
        self.title = title
        self.detail = detail
        self.predictedFor = predictedFor
        self.confidence = confidence
        self.actionNeeded = actionNeeded
    }
}

// MARK: - The Prediction Engine

struct PredictionEngine {
    /// The ship watches patterns and speaks before the patient must wonder.
    static func predict(from history: [String], now: Date = Date()) -> [Prediction] {
        var predictions: [Prediction] = []
        let calendar = Calendar.current

        // Medication: if it's been ~12h since last dose, the next is due.
        // (Real wiring reads HealthKit / med log on device.)
        predictions.append(Prediction(
            domain: .medication,
            title: "Medication window approaching",
            detail: "Based on your pattern, your next dose window opens soon. No need to calculate — the ship is watching.",
            predictedFor: calendar.date(byAdding: .hour, value: 2, to: now)!,
            confidence: .gentle,
            actionNeeded: "Take when ready"
        ))

        // Rest: the ship notices when the day has been long.
        predictions.append(Prediction(
            domain: .rest,
            title: "The day has been full",
            detail: "You've been going since morning. The ship suggests rest before evening — not as an order, as care.",
            predictedFor: now,
            confidence: .gentle
        ))

        // Weather: tomorrow's sky, today.
        predictions.append(Prediction(
            domain: .weather,
            title: "Tomorrow's sky",
            detail: "Check the weatherman before you plan. Rain or snow changes everything — the ship will tell you tonight.",
            predictedFor: calendar.date(byAdding: .day, value: 1, to: now)!,
            confidence: .gentle
        ))

        return predictions
    }

    /// Safety: predict risk before it becomes Floor 911.
    /// The kindest prediction is the one that prevents the emergency.
    static func safetyWatch(signals: [String]) -> Prediction? {
        let joined = signals.joined(separator: " ").lowercased()
        if joined.contains("missed") && joined.contains("medication") {
            return Prediction(
                domain: .safety,
                title: "Gentle check-in",
                detail: "A dose may have been missed. No alarm — just a hand on your shoulder.",
                predictedFor: Date(),
                confidence: .firm,
                actionNeeded: "Confirm you're okay"
            )
        }
        return nil
    }
}

// MARK: - The Promise

struct PatientPromise {
    static let text = """
    You never have to predict the future.
    You never have to hold tomorrow in your head.
    You never have to remember what comes next.
    The ship remembers. The ship watches. The ship tells you —
    gently, before you need to ask.
    That is the whole of it.
    """
}
