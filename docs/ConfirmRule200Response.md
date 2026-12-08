# ConfirmRule200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**ConfirmRule200ResponseData**](ConfirmRule200ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.confirm_rule200_response import ConfirmRule200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmRule200Response from a JSON string
confirm_rule200_response_instance = ConfirmRule200Response.from_json(json)
# print the JSON string representation of the object
print(ConfirmRule200Response.to_json())

# convert the object into a dict
confirm_rule200_response_dict = confirm_rule200_response_instance.to_dict()
# create an instance of ConfirmRule200Response from a dict
confirm_rule200_response_from_dict = ConfirmRule200Response.from_dict(confirm_rule200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


