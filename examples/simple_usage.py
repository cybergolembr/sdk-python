from cybergolem_sdk import CyberGolemSDK

# Simulation of a production python app
logger = CyberGolemSDK(
    api_key='your_api_key_here',
    base_url='http://localhost:8080', # Replace with your server URL
    asset_id='python_backend_01',
    type='application'
)

print('--- CyberGolem SDK Python Example ---')

# Usage examples
logger.info('API server started', {'port': 5000})
logger.warn('Disk space low', {'remaining_mb': 150})
logger.error('Unhandled exception in middleware', {'error': 'KeyError', 'trace': '...'})
logger.debug('Cache hit for key: user_profile')

print('Logs sent (check your terminal or monitor server)')
