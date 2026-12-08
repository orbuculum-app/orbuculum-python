# UpdateRule200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule** | [**Rule**](Rule.md) |  | [optional] 
**conflicts** | **List[int]** | Ids of the conflicting active rules, ascending | [optional] 

## Example

```python
from orbuculum_client.models.update_rule200_response_data import UpdateRule200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRule200ResponseData from a JSON string
update_rule200_response_data_instance = UpdateRule200ResponseData.from_json(json)
# print the JSON string representation of the object
print(UpdateRule200ResponseData.to_json())

# convert the object into a dict
update_rule200_response_data_dict = update_rule200_response_data_instance.to_dict()
# create an instance of UpdateRule200ResponseData from a dict
update_rule200_response_data_from_dict = UpdateRule200ResponseData.from_dict(update_rule200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


