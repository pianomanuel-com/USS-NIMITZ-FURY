// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "BridgeApp",
    platforms: [.macOS("13.0"), .iOS("16.0")],
    products: [
        .executable(name: "BridgeApp", targets: ["BridgeApp"])
    ],
    targets: [
        .executableTarget(name: "BridgeApp", path: "Sources/BridgeApp")
    ]
)
