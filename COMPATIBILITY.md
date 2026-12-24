# Compatibility

| Skills version | BIS reference | Evidence | Claim |
| --- | --- | --- | --- |
| Unreleased | [v1.0.0](https://github.com/PokeThatWizard/business-integration-simulator/releases/tag/v1.0.0) | [Historical studies](PROJECT_HISTORY.md) on Windows x86-64 using Python 3.14.3 | Reference for development. No skill version certified. |

The initial executable revision is `74fd2325c033189f2853898f0137271028918748`. Verify the downloaded archive against its published SHA256SUMS and check the extracted REVISION and `bis --version`. Keep the authoring skill version separate from the simulator version.

## Public contracts at the reference release

- [Installation and launch](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/README.md), [configuration and workflows](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/configuration.md), [OpenAPI subset](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/openapi.md)
- [Management API](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/management-api.md), [verification](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/verification.md), [operations](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/operations.md)
- [Workspaces](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/workspace.md), [designer](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/designer.md), [shared access](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/shared.md), [compatibility policy](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/compatibility.md)

## Adding a supported combination

Record the skills tag or commit, simulator version and revision, operating system, client prerequisites, commands and observed results. Test the positive replay, deliberately wrong expectation and clean recovery. Document unsupported features and unresolved cases. A reference release or successful run on one platform does not establish support for other releases or platforms.
