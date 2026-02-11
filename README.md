# CyberGolem Python SDK
SDK for sending logs and warnings to CyberGolem Monitoring.

## Installation

```bash
pip install cybergolem-sdk
```

## Usage

```python
from cybergolem_sdk import CyberGolemSDK

sdk = CyberGolemSDK(
    api_key='YOUR_API_KEY',
    base_url='https://monitor.cybergolem.com.br',
    asset_id='YOUR_ASSET_ID',
    type='application' # or 'instance'
)

# Send logs
sdk.info('Application started successfully')
sdk.warn('Memory usage is high', {'usage': '85%'})
sdk.error('Failed to process request', {'error': 'Database connection timeout'})
```
