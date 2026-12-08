# GetRule200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule** | [**Rule**](Rule.md) |  | [optional] 
**versions** | [**List[RuleVersion]**](RuleVersion.md) | Every version, ascending | [optional] 

## Example

```python
from orbuculum_client.models.get_rule200_response_data import GetRule200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of GetRule200ResponseData from a JSON string
get_rule200_response_data_instance = GetRule200ResponseData.from_json(json)
# print the JSON string representation of the object
print(GetRule200ResponseData.to_json())

# convert the object into a dict
get_rule200_response_data_dict = get_rule200_response_data_instance.to_dict()
# create an instance of GetRule200ResponseData from a dict
get_rule200_response_data_from_dict = GetRule200ResponseData.from_dict(get_rule200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


