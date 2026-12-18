# Dagster Review Checklist

## Asset Dependencies
- [ ] Review asset dependencies ensure all necessary assets are included.
- [ ] Verify asset keys used are correct and unique.

## Partition Behavior
- [ ] Ensure partitions are configured properly in assets/jobs.
- [ ] Verify that partition mappings align with expected outputs.

## Resource Configuration
- [ ] Check resource configurations and ensure they are set as intended.
- [ ] Validate all required resources are instantiated correctly in contexts.

## Tests for Failure Paths
- [ ] Ensure tests cover failure scenarios, including edge cases.
- [ ] Verify that all failure paths are handled appropriately in code.