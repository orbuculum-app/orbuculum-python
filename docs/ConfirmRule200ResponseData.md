# ConfirmRule200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule** | [**Rule**](Rule.md) |  | [optional] 
**conflicts** | **List[int]** | Ids of the conflicting active rules found, ascending | [optional] 

## Example

```python
from orbuculum_client.models.confirm_rule200_response_data import ConfirmRule200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmRule200ResponseData from a JSON string
confirm_rule200_response_data_instance = ConfirmRule200ResponseData.from_json(json)
# print the JSON string representation of the object
print(ConfirmRule200ResponseData.to_json())

# convert the object into a dict
confirm_rule200_response_data_dict = confirm_rule200_response_data_instance.to_dict()
# create an instance of ConfirmRule200ResponseData from a dict
confirm_rule200_response_data_from_dict = ConfirmRule200ResponseData.from_dict(confirm_rule200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


