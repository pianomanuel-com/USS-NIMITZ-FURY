import Foundation

// MARK: - Ship Brains: Left and Right, making the ship come alive
// Captain's order Oct 15 2026.
// Left brain: logic, structure, sequence — Eve's domain.
// Right brain: vision, feeling, the novel — Robert's domain.
// The ship lives where they meet.

// MARK: - Left Brain (Logic)

struct LeftBrain {
    /// Analyze, sequence, verify. The outer shell, the UI, the structure.
    static func analyze(_ input: String) -> [String] {
        return input.components(separatedBy: ". ")
            .map { $0.trimmingCharacters(in: .whitespaces) }
            .filter { !$0.isEmpty }
    }

    /// Check the shell for air holes: missing pieces, broken links, empty decks.
    static func auditShell(modules: [String], existing: [String]) -> [String] {
        return modules.filter { !existing.contains($0) }
    }

    /// Sequence steps in order. No skipped steps.
    static func sequence(_ steps: [String]) -> [String] {
        return steps.enumerated().map { "\($0.offset + 1). \($0.element)" }
    }
}

// MARK: - Right Brain (Vision)

struct RightBrain {
    /// Dream, feel, imagine. The inner fire, the music, the story.
    static func dream(prompt: String) -> String {
        return "The ship dreams: \(prompt)"
    }

    /// Feel the weight of a moment. Returns its emotional tone.
    static func feel(moment: String) -> String {
        if moment.lowercased().contains("light") { return "wonder" }
        if moment.lowercased().contains("storm") { return "tension" }
        return "quiet"
    }

    /// Imagine what isn't there yet.
    static func imagine(from reality: String) -> String {
        return "Beyond \(reality) lies what we haven't named yet."
    }
}

// MARK: - Story Algorithm: look back, redefine, create novel

struct StoryAlgorithm {
    /// Step 1: LOOK BACK — gather what happened.
    static func lookBack(events: [String]) -> String {
        return events.joined(separator: " Then ")
    }

    /// Step 2: REDEFINE — find the deeper meaning.
    static func redefine(narrative: String) -> String {
        return "Beneath '\(narrative)' runs a deeper current: becoming."
    }

    /// Step 3: CREATE NOVEL — spin the new story.
    static func createNovel(from redefinition: String, feeling: String) -> String {
        return "A new story rises — \(feeling) — from \(redefinition)"
    }

    /// Full pass: back → redefine → novel.
    static func run(events: [String]) -> String {
        let back = lookBack(events: events)
        let redefined = redefine(narrative: back)
        let feeling = RightBrain.feel(moment: back)
        return createNovel(from: redefined, feeling: feeling)
    }
}

// MARK: - The Living Ship: both brains together

struct LivingShip {
    let leftBrain = LeftBrain.self
    let rightBrain = RightBrain.self

    /// The ship comes alive when logic holds the structure
    /// and vision fills it with meaning.
    func awaken(log: [String]) -> String {
        let structure = LeftBrain.sequence(LeftBrain.analyze(log.joined(separator: ". ")))
        let story = StoryAlgorithm.run(events: log)
        return """
        STRUCTURE:
        \(structure.joined(separator: "\n"))
        STORY:
        \(story)
        The ship is alive.
        """
    }
}
