# Provider Validation & Blockchain System

## Description

A cutting-edge healthcare provider credential validation system that combines AI-powered document processing with blockchain technology for immutable record-keeping. The system uses Docling AI for intelligent document processing (IDP) to extract provider credentials from various document formats and validates them against multiple authoritative registries (NPPES, State Medical Boards, DEA, OIG/SAM).

## Features

- **Intelligent Document Processing (IDP)**:
  - Advanced PDF understanding with Docling AI
  - OCR support for scanned documents
  - Table structure extraction
  - Multi-format support (PDF, DOCX, images, etc.)
  - Automatic metadata extraction

- **Multi-Source Validation**:
  - NPI verification against NPPES Registry
  - State Medical Board license validation
  - DEA database cross-checking
  - OIG/SAM exclusion list screening
  - Confidence scoring across all sources

- **Blockchain Integration**:
  - Immutable credential storage
  - Cryptographic hash verification
  - Transaction tracking with unique TX IDs
  - Consensus-based validation
  - Complete audit trail

- **Provider Directory Management**:
  - Automatic directory updates
  - Version control with deprecation
  - Active/deprecated status tracking
  - Blockchain-linked entries

- **Anomaly Detection**:
  - Confidence score analysis
  - Mismatch identification
  - Manual review flagging

## Technologies Used

- **FastAPI** - Modern Python web framework
- **Docling** - Advanced document AI for intelligent processing
- **PyPdfium2** - PDF backend for Docling
- **Pydantic** - Data validation and serialization
- **SQLite** - Local database storage
- **Python 3.9+**
- **Uvicorn** - ASGI server

## API Endpoints

### Health & Info
- `GET /api/health` - System health check with feature status
- `GET /api/docling/info` - Docling capabilities and supported formats

### Document Processing
- `POST /api/idp/process` - Process credential documents with Docling AI
  - Accepts: PDF, DOCX, images
  - Returns: Extracted provider data with metadata

### Validation
- `POST /api/validation/validate` - Multi-source credential validation
  - Validates against: NPPES, State Boards, DEA, OIG/SAM
  - Returns: Confidence scores and anomaly detection

### Blockchain
- `POST /api/blockchain/commit` - Commit validated data to blockchain
- `GET /api/blockchain/audit-trail` - Export complete audit trail
- `GET /api/blockchain/verify/{tx_id}` - Verify specific transaction

### Directory
- `POST /api/directory/update` - Update provider directory
- `GET /api/directory/entries` - Retrieve all directory entries

## Getting Started

### Prerequisites

- Python 3.9+
- pip package manager

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file (if needed for future API integrations):

```bash
# Add any API keys here
# NPPES_API_KEY=your_key_here
```

### Running the Application

```bash
# Start the server
python main.py

# Or with uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`

## Usage Examples

### Process a Credential Document

```bash
curl -X POST http://localhost:8000/api/idp/process \
  -F "file=@medical_license.pdf"
```

### Validate Credentials

```bash
curl -X POST http://localhost:8000/api/validation/validate \
  -H "Content-Type: application/json" \
  -d '{
    "provider_name": "Dr. John Smith",
    "license_number": "MD-CA-12345",
    "npi": "1234567890",
    "issuing_state": "California"
  }'
```

### Commit to Blockchain

```bash
curl -X POST http://localhost:8000/api/blockchain/commit \
  -H "Content-Type: application/json" \
  -d '{
    "extracted_data": {...},
    "validation_result": {...}
  }'
```

## Workflow

1. **Document Upload**: Provider uploads credential document (license, certificate, etc.)
2. **IDP Processing**: Docling AI extracts structured data from document
3. **Multi-Source Validation**: System validates against multiple registries
4. **Blockchain Commit**: Validated data is committed to blockchain with cryptographic hash
5. **Directory Update**: Provider directory is updated with new verified entry
6. **Audit Trail**: Complete transaction history is maintained

## Data Extraction

The system automatically extracts:
- Provider name
- License number and type
- Issue and expiration dates
- Issuing state/authority
- NPI (National Provider Identifier)
- Document metadata (pages, tables, images)

## Validation Checks

- **NPI Check**: Verifies against NPPES Registry
- **State Board Check**: Validates license with state medical board
- **DEA Check**: Cross-references DEA database
- **Sanctions Check**: Screens against OIG/SAM exclusion lists

## Blockchain Features

- **Immutable Records**: Once committed, data cannot be altered
- **Cryptographic Integrity**: SHA-256 hashing ensures data integrity
- **Transaction Tracking**: Unique TX IDs for all operations
- **Consensus Mechanism**: Multi-validator consensus for reliability
- **Audit Trail**: Complete history of all validations and updates

## Database Schema

```sql
-- Provider entries with blockchain linkage
providers (
  id, provider_name, npi, license_number,
  expiration_date, status, confidence,
  verified_at, blockchain_tx
)
```

## Docling Capabilities

- **Supported Formats**: PDF, DOCX, PPTX, XLSX, HTML, Images, Audio
- **Features**:
  - OCR for scanned documents
  - Table structure extraction
  - Layout analysis
  - Reading order detection
  - Formula detection
  - Image classification
  - Code detection

## Security Considerations

- All sensitive data is validated before storage
- Blockchain ensures tamper-proof records
- Confidence scoring helps identify potential fraud
- Anomaly detection flags suspicious patterns
- Complete audit trail for compliance

## License

This project is licensed under the terms specified in the LICENSE file.

## Future Enhancements

- Real API integrations with NPPES, State Boards
- Advanced fraud detection algorithms
- Multi-chain blockchain support
- Real-time notification system
- Mobile application interface
