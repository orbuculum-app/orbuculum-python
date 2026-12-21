# EtherscanKeyStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | 
**data** | [**EtherscanKeyStatusResponseData**](EtherscanKeyStatusResponseData.md) |  | 

## Example

```python
from orbuculum_client.models.etherscan_key_status_response import EtherscanKeyStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of EtherscanKeyStatusResponse from a JSON string
etherscan_key_status_response_instance = EtherscanKeyStatusResponse.from_json(json)
# print the JSON string representation of the object
print(EtherscanKeyStatusResponse.to_json())

# convert the object into a dict
etherscan_key_status_response_dict = etherscan_key_status_response_instance.to_dict()
# create an instance of EtherscanKeyStatusResponse from a dict
etherscan_key_status_response_from_dict = EtherscanKeyStatusResponse.from_dict(etherscan_key_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


