import requests
import json
from datetime import datetime

class CyberGolemSDK:
    def __init__(self, api_key, base_url, asset_id, type='application'):
        if not api_key:
            raise ValueError('API Key is required')
        if not base_url:
            raise ValueError('Base URL is required')
        if not asset_id:
            raise ValueError('Asset ID is required')

        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.asset_id = asset_id
        self.type = type
        self.session = requests.Session()
        self.session.headers.update({
            'x-api-key': self.api_key,
            'Content-Type': 'application/json'
        })

    def _log(self, level, message, context=None):
        payload = {
            'type': self.type,
            'asset_id': self.asset_id,
            'log': {
                'level': level,
                'message': message,
                'timestamp': datetime.utcnow().isoformat() + 'Z',
                'context': json.dumps(context) if context else None
            }
        }

        try:
            response = self.session.post(f"{self.base_url}/api/v1/ingest-logs", json=payload)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"[CyberGolemSDK] Failed to send log: {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"Response: {e.response.text}")

    def info(self, message, context=None):
        self._log('info', message, context)

    def warn(self, message, context=None):
        self._log('warn', message, context)

    def error(self, message, context=None):
        self._log('error', message, context)

    def debug(self, message, context=None):
        self._log('debug', message, context)
