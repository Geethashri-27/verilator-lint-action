# Verilator Lint Action

## Inputs

### files

Space separated list of .sv files

### severity

warning or error

## Outputs

### result-json

JSON containing pass/fail results

## Example

```yaml
- uses: YOUR_USERNAME/verilator-lint-action@v1
  with:
    files: "alu.sv cpu.sv"
    severity: warning
