# RememberRule201Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**RememberRule201ResponseData**](RememberRule201ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.remember_rule201_response import RememberRule201Response

# TODO update the JSON string below
json = "{}"
# create an instance of RememberRule201Response from a JSON string
remember_rule201_response_instance = RememberRule201Response.from_json(json)
# print the JSON string representation of the object
print(RememberRule201Response.to_json())

# convert the object into a dict
remember_rule201_response_dict = remember_rule201_response_instance.to_dict()
# create an instance of RememberRule201Response from a dict
remember_rule201_response_from_dict = RememberRule201Response.from_dict(remember_rule201_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


