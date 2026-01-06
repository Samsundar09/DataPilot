# DataPilot

**Next-Generation Drilling Rig Time Series Data Visualization Platform**

## Overview

DataPilot is a high-performance, user-friendly application designed to visualize and analyze time series data from drilling rigs. It addresses the limitations of legacy historian systems by providing:

- Intuitive drag-and-drop tag selection
- Batch data loading for improved performance
- Multiple visualization formats
- Lightweight data export/import for offline troubleshooting
- Efficient handling of high-frequency data (3000-5000 tags per rig)

## Project Structure

```
DataPilot/
├── frontend/              # React/Vue frontend application
│   └── src/
│       ├── components/    # Reusable UI components
│       ├── pages/         # Page-level components
│       ├── services/      # API and data services
│       ├── utils/         # Utility functions
│       ├── hooks/         # Custom React hooks
│       ├── contexts/      # React contexts for state management
│       ├── assets/        # Images, icons, styles
│       └── types/         # TypeScript type definitions
├── backend/               # Node.js/Python backend API
│   └── src/
│       ├── api/           # API routes and controllers
│       ├── services/      # Business logic services
│       ├── models/        # Data models
│       ├── utils/         # Utility functions
│       ├── middleware/    # Express middleware
│       └── config/        # Configuration files
├── shared/                # Shared code between frontend and backend
│   ├── types/             # Shared TypeScript types
│   ├── constants/         # Shared constants
│   └── validators/        # Data validation schemas
├── data-export/           # HMI data export module
├── docs/                  # Documentation
├── tests/                 # Test suites
│   ├── frontend/          # Frontend tests
│   ├── backend/           # Backend tests
│   └── integration/       # Integration tests
├── config/                # Environment and deployment configs
└── scripts/               # Build and deployment scripts
```

## Quick Start

(To be added after implementation)

## Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [Features & Requirements](docs/FEATURES.md)
- [Presentation](docs/PRESENTATION.html)

## Technology Stack

(To be finalized based on architecture decisions)

## License

(To be determined)

## Contributors

Ensign Energy Services Inc.
