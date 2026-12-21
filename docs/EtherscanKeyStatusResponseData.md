# EtherscanKeyStatusResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_set** | **bool** | Whether the workspace has a stored Etherscan API key | 
**last4** | **str** | Last 4 characters of the stored key; null when no key is stored or the key is shorter than 8 characters | 

## Example

```python
from orbuculum_client.models.etherscan_key_status_response_data import EtherscanKeyStatusResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of EtherscanKeyStatusResponseData from a JSON string
etherscan_key_status_response_data_instance = EtherscanKeyStatusResponseData.from_json(json)
# print the JSON string representation of the object
print(EtherscanKeyStatusResponseData.to_json())

# convert the object into a dict
etherscan_key_status_response_data_dict = etherscan_key_status_response_data_instance.to_dict()
# create an instance of EtherscanKeyStatusResponseData from a dict
etherscan_key_status_response_data_from_dict = EtherscanKeyStatusResponseData.from_dict(etherscan_key_status_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


