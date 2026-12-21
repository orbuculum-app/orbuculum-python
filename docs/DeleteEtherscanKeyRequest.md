# DeleteEtherscanKeyRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | Workspace ID | 

## Example

```python
from orbuculum_client.models.delete_etherscan_key_request import DeleteEtherscanKeyRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteEtherscanKeyRequest from a JSON string
delete_etherscan_key_request_instance = DeleteEtherscanKeyRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteEtherscanKeyRequest.to_json())

# convert the object into a dict
delete_etherscan_key_request_dict = delete_etherscan_key_request_instance.to_dict()
# create an instance of DeleteEtherscanKeyRequest from a dict
delete_etherscan_key_request_from_dict = DeleteEtherscanKeyRequest.from_dict(delete_etherscan_key_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


