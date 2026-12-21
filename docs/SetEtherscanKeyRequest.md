# SetEtherscanKeyRequest

Request body for storing or replacing a workspace's Etherscan API key

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | ID of the workspace | 
**api_key** | **str** | The Etherscan API key. Surrounding whitespace is removed; an empty value is refused (use /api/import/delete-etherscan-key to remove the key). | 

## Example

```python
from orbuculum_client.models.set_etherscan_key_request import SetEtherscanKeyRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetEtherscanKeyRequest from a JSON string
set_etherscan_key_request_instance = SetEtherscanKeyRequest.from_json(json)
# print the JSON string representation of the object
print(SetEtherscanKeyRequest.to_json())

# convert the object into a dict
set_etherscan_key_request_dict = set_etherscan_key_request_instance.to_dict()
# create an instance of SetEtherscanKeyRequest from a dict
set_etherscan_key_request_from_dict = SetEtherscanKeyRequest.from_dict(set_etherscan_key_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


