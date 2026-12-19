# fleet-health-dashboard

Turns raw health snapshots from **AWS, Windows, Linux and Oracle hosts** into one self-contained HTML dashboard (inline SVG, zero dependencies) that an agent can regenerate on demand and attach to a ticket or email.

> `data/fleet.sample.json` is **sample data**.

## Pipeline
```mermaid
flowchart LR
  A[AWS CloudWatch] --> N
  B[Windows WinRM health] --> N
  C[Linux via jump hosts] --> N
  D[Oracle DB checks] --> N
  N[Normalise to fleet.json] --> R[dashboard.py]
  R --> H[docs/dashboard.html]
  H --> E[Email / ticket / static site]
```

## Run
```bash
uv run src/dashboard.py     # then open docs/dashboard.html
```

## Thresholds
```mermaid
flowchart LR
  v[metric %] -->|< 75| ok[teal]
  v -->|75 - 89| warn[amber]
  v -->|>= 90| bad[red + listed under Attention]
```

## Sample: disk usage by host
```mermaid
xychart-beta
  title "Disk used % (sample)"
  x-axis [db-prod-01, db-prod-02, app-01, win-app-01, win-db-02, jump-01]
  y-axis "%" 0 --> 100
  bar [81, 64, 37, 52, 91, 30]
```
