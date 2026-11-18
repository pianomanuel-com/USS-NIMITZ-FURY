import SwiftUI

struct BridgeView: View {
    var body: some View {
        NavigationStack {
            VStack(spacing: 24) {
                Text("USS Nimitz Fury")
                    .font(.largeTitle).bold()
                Text("Bridge — Native Alpha")
                    .font(.title2).foregroundStyle(.secondary)
                NavigationLink("Enter the Bridge", destination: DeckView())
                    .buttonStyle(.borderedProminent)
            }
            .padding()
            .navigationTitle("Nimitz Fury")
        }
    }
}

struct DeckView: View {
    var body: some View {
        Text("Bridge deck — under construction")
            .navigationTitle("Bridge")
    }
}
