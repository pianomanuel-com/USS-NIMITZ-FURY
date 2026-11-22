# Goodboy — Microsoft-native target architecture

**Status:** Design baseline / prototype only. No production identity, database, or hosting connection is configured.

## Target stack

- **Application:** ASP.NET Core 8+ with a Blazor Web App (interactive server components where appropriate).
- **Identity:** Microsoft Entra ID using OpenID Connect; authorize by immutable tenant ID + object ID and app roles, never by display name alone.
- **Data:** Microsoft SQL Server, accessed through Microsoft.Data.SqlClient / EF Core with managed identity.
- **Secrets:** Azure Key Vault; no credentials in source, browser storage, CI logs, or exchange packages.
- **Observability:** Application Insights / Azure Monitor with security audit events and correlation IDs.
- **UI:** Fluent UI design language; keep accessible keyboard navigation, semantic landmarks, and high-contrast states.
- **Hosting target:** Microsoft Azure App Service or an equivalent private Azure-hosted service. A private Vercel preview is only a temporary review host if explicitly configured with deployment protection.

## Trust boundaries

1. Browser code is presentation only. It must never enforce the lockout or hold a database credential.
2. ASP.NET Core server endpoints enforce authorization and rate limits.
3. Entra ID is the identity authority. Captain access requires a verified tenant ID and immutable object ID supplied through a secure admin enrollment process.
4. SQL access uses the server workload's managed identity, scoped to the named database and minimum required roles.
5. SQL Server must not accept arbitrary browser connections. Restrict network ingress to the application service/private network and require TLS.
6. No database schema change, migration, backup restore, cleanup, or production write is part of this prototype.

## Required identity bindings before activation

- Captain Entra tenant ID: **UNSET — verify out of band**.
- Captain Entra object ID: **UNSET — verify out of band**.
- SQL workload managed-identity tenant/object/resource IDs: **UNSET — verify server ownership**.
- SQL server FQDN, database name, TLS policy, and private-network route: **UNSET — verify with server owner**.

Do not substitute a username, email address, hostname string, shared SQL login, or client-side flag for these immutable identity bindings.

## Deployment posture

- Private repository and private preview only.
- No public DNS, public alias, or production promotion.
- Require authentication at the hosting layer and again in the application.
- Production release remains a manual Captain-approved gate after security and SQA evidence is reviewed.
