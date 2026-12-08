# RememberRule201ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule** | [**Rule**](Rule.md) |  | [optional] 
**conflicts** | **List[int]** | Ids of the conflicting active rules, ascending | [optional] 

## Example

```python
from orbuculum_client.models.remember_rule201_response_data import RememberRule201ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of RememberRule201ResponseData from a JSON string
remember_rule201_response_data_instance = RememberRule201ResponseData.from_json(json)
# print the JSON string representation of the object
print(RememberRule201ResponseData.to_json())

# convert the object into a dict
remember_rule201_response_data_dict = remember_rule201_response_data_instance.to_dict()
# create an instance of RememberRule201ResponseData from a dict
remember_rule201_response_data_from_dict = RememberRule201ResponseData.from_dict(remember_rule201_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


