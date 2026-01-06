# DataPilot Architecture

## System Overview

DataPilot is designed as a modern, scalable application for visualizing time series data from drilling rigs. The architecture prioritizes performance, scalability, and user experience.

## High-Level Architecture

```mermaid
graph TB
    subgraph "Drilling Rig - HMI"
        A[Ignition HMI] --> B[Data Export Module]
        B --> C[Lightweight File Format<br/>Parquet/MessagePack]
    end

    subgraph "Cloud/Network Transfer"
        C --> D[Cloud Storage/Email]
    end

    subgraph "DataPilot Application"
        D --> E[File Import]
        F[Database<br/>TimescaleDB/InfluxDB] --> G[Backend API<br/>Node.js/Python]
        E --> G
        G --> H[Frontend<br/>React/Vue]
        H --> I[Visualization Engine<br/>Plotly/D3.js/Apache ECharts]
    end

    subgraph "User Interface"
        I --> J[Tag Browser]
        I --> K[Chart Workspace]
        I --> L[Export Tools]
    end
```

## Component Architecture

```mermaid
graph LR
    subgraph "Frontend Layer"
        A1[Tag Browser Component]
        A2[Chart Workspace]
        A3[Visualization Components]
        A4[Data Manager]
        A5[State Management<br/>Redux/Zustand]
    end

    subgraph "API Layer"
        B1[REST/GraphQL API]
        B2[WebSocket Server<br/>Real-time Updates]
        B3[File Upload Handler]
        B4[Query Optimizer]
    end

    subgraph "Service Layer"
        C1[Tag Management Service]
        C2[Data Query Service]
        C3[Export/Import Service]
        C4[Aggregation Service]
        C5[Caching Layer<br/>Redis]
    end

    subgraph "Data Layer"
        D1[Time Series Database]
        D2[Metadata Database<br/>PostgreSQL]
        D3[Object Storage<br/>MinIO/S3]
    end

    A4 --> B1
    A4 --> B2
    B1 --> C1
    B1 --> C2
    B3 --> C3
    B2 --> C4
    C1 --> D2
    C2 --> D1
    C3 --> D3
    C4 --> D1
    C2 --> C5
```

## Data Flow Architecture

```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant API
    participant Cache
    participant Database
    participant FileStorage

    Note over User,FileStorage: Scenario 1: Loading Data from Database
    User->>Frontend: Select tags & timeframe
    Frontend->>Frontend: Batch selections
    User->>Frontend: Click "Load Data"
    Frontend->>API: POST /api/data/query {tags, timeRange}
    API->>Cache: Check cache
    alt Cache Hit
        Cache-->>API: Return cached data
    else Cache Miss
        API->>Database: Query time series data
        Database-->>API: Return data
        API->>Cache: Store in cache
    end
    API-->>Frontend: Return data payload
    Frontend->>Frontend: Render visualizations

    Note over User,FileStorage: Scenario 2: Importing HMI Export File
    User->>Frontend: Upload file from HMI
    Frontend->>API: POST /api/import {file}
    API->>FileStorage: Store original file
    API->>API: Parse & validate file
    API->>Database: Optionally store data
    API-->>Frontend: Return data payload
    Frontend->>Frontend: Render visualizations
```

## Technology Stack Recommendations

### Frontend
- **Framework**: React 18+ with TypeScript
  - Modern, component-based architecture
  - Strong ecosystem and performance
  - TypeScript for type safety
- **State Management**: Zustand or Redux Toolkit
  - Zustand: Lightweight, simple API
  - Redux Toolkit: More robust for complex state
- **Visualization**: Apache ECharts or Plotly.js
  - ECharts: Superior performance for large datasets, rich interactions
  - Plotly.js: Wide variety of chart types
- **UI Framework**: Material-UI (MUI) or Ant Design
  - Professional components
  - Drag-and-drop support
- **Data Grid**: AG-Grid or TanStack Table
  - High-performance virtual scrolling
  - Column grouping and filtering

### Backend
- **Runtime**: Node.js with Express or Python with FastAPI
  - Node.js: Better for real-time features, unified JavaScript
  - Python: Better data processing libraries (Pandas, NumPy)
- **API Style**: REST with optional GraphQL for complex queries
- **Caching**: Redis
  - Fast in-memory caching
  - Query result caching
  - Session management

### Database
- **Time Series**: TimescaleDB (PostgreSQL extension) or InfluxDB
  - TimescaleDB: SQL familiarity, better join support
  - InfluxDB: Purpose-built for time series
- **Metadata**: PostgreSQL
  - Tag definitions, user preferences, configurations
- **File Storage**: MinIO (self-hosted) or S3 (cloud)

### Data Export Format
- **Recommendation**: Apache Parquet or MessagePack
  - **Parquet**: Columnar format, excellent compression (10-100x), widely supported
  - **MessagePack**: Binary JSON, compact, fast serialization
- **Alternative**: Protocol Buffers or compressed JSON

### Performance Optimization
- **Data Aggregation**: Pre-computed aggregates for common time ranges
- **Chunking**: Load data in chunks for large time ranges
- **Virtual Scrolling**: For tag browsers and data tables
- **Web Workers**: Offload data processing from main thread
- **Streaming**: Stream large datasets to frontend

## Deployment Architecture

```mermaid
graph TB
    subgraph "Production Environment"
        LB[Load Balancer<br/>Nginx]

        subgraph "Application Tier"
            FE1[Frontend Server 1]
            FE2[Frontend Server 2]
            BE1[Backend API 1]
            BE2[Backend API 2]
        end

        subgraph "Data Tier"
            DB[(TimescaleDB<br/>Primary)]
            DBR[(TimescaleDB<br/>Replica)]
            CACHE[(Redis Cluster)]
            OBJ[Object Storage]
        end

        LB --> FE1
        LB --> FE2
        FE1 --> BE1
        FE2 --> BE2
        BE1 --> DB
        BE2 --> DB
        DB --> DBR
        BE1 --> CACHE
        BE2 --> CACHE
        BE1 --> OBJ
        BE2 --> OBJ
    end
```

## Security Considerations

1. **Authentication & Authorization**
   - JWT-based authentication
   - Role-based access control (RBAC)
   - API key management for HMI exports

2. **Data Security**
   - Encrypted data transfer (HTTPS/TLS)
   - Encrypted storage for sensitive data
   - Input validation and sanitization

3. **File Upload Security**
   - File size limits
   - File type validation
   - Virus scanning for uploaded files
   - Isolated processing environment

## Scalability Strategy

1. **Horizontal Scaling**
   - Stateless API servers
   - Load balancing across multiple instances
   - Database read replicas

2. **Data Management**
   - Data retention policies
   - Automatic downsampling of old data
   - Partitioning by time range
   - Archive old data to cold storage

3. **Caching Strategy**
   - Query result caching (15-60 minutes TTL)
   - Tag metadata caching
   - User preference caching
   - CDN for static assets

## Data Model

### Time Series Data Schema

```typescript
interface TimeSeriesDataPoint {
  timestamp: Date;
  tagId: string;
  value: number | string | boolean;
  quality: 'GOOD' | 'BAD' | 'UNCERTAIN';
}

interface Tag {
  id: string;
  name: string;
  description: string;
  unit: string;
  dataType: 'FLOAT' | 'INT' | 'BOOLEAN' | 'STRING';
  rigId: string;
  category: string;
  samplingRate: number; // in Hz
}

interface Rig {
  id: string;
  name: string;
  location: string;
  timezone: string;
}
```

### HMI Export File Format

```typescript
interface HMIExportFile {
  version: string;
  metadata: {
    rigId: string;
    rigName: string;
    exportTime: Date;
    startTime: Date;
    endTime: Date;
    tagCount: number;
    dataPoints: number;
    description?: string; // e.g., "Pump failure on 2025-01-05"
  };
  tags: Tag[];
  data: {
    [tagId: string]: TimeSeriesDataPoint[];
  };
  compression: 'gzip' | 'lz4' | 'none';
}
```

## Performance Targets

- **Data Loading**: < 2 seconds for 1M data points
- **Visualization Rendering**: < 500ms for initial render
- **Tag Browser**: < 100ms search/filter response
- **File Import**: < 5 seconds for 10MB file
- **Concurrent Users**: Support 50+ simultaneous users
- **File Size**: 50-100x smaller than CSV export

## Future Enhancements

1. **Real-time Monitoring**: WebSocket connection to live rig data
2. **Alerting System**: Configurable alerts on tag values
3. **Machine Learning**: Anomaly detection on time series data
4. **Collaboration**: Share views and annotations with team
5. **Mobile App**: React Native mobile application
6. **Offline Mode**: Progressive Web App with offline capabilities
