import SwiftUI

// Session state for the app. No credentials are stored here —
// authentication is delegated to Robert's auth backend via LoginView.
final class AuthState: ObservableObject {
    @Published var isAuthenticated = false
    @Published var username = ""

    func signIn(username: String) {
        self.username = username
        self.isAuthenticated = true
    }

    func signOut() {
        self.username = ""
        self.isAuthenticated = false
    }
}

// Root view: gates the app behind the login prompt until authenticated,
// then presents the main tab interface (Canvas + Database).
struct ContentView: View {
    @StateObject private var auth = AuthState()

    var body: some View {
        Group {
            if auth.isAuthenticated {
                MainTabView()
            } else {
                LoginView()
            }
        }
        .environmentObject(auth)
    }
}

// Main tab interface shown after a successful sign-in.
struct MainTabView: View {
    var body: some View {
        TabView {
            NavigationStack {
                CanvasView()
            }
            .tabItem {
                Label("Canvas", systemImage: "cube.transparent")
            }

            NavigationStack {
                DatabaseView()
            }
            .tabItem {
                Label("Database", systemImage: "cylinder.fill")
            }
        }
    }
}
