# UpdateRule409Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**error** | **str** |  | [optional] 
**details** | **List[object]** |  | [optional] 
**conflicts** | **List[int]** | Ids of the conflicting active rules; only on a conflict refusal | [optional] 

## Example

```python
from orbuculum_client.models.update_rule409_response import UpdateRule409Response

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRule409Response from a JSON string
update_rule409_response_instance = UpdateRule409Response.from_json(json)
# print the JSON string representation of the object
print(UpdateRule409Response.to_json())

# convert the object into a dict
update_rule409_response_dict = update_rule409_response_instance.to_dict()
# create an instance of UpdateRule409Response from a dict
update_rule409_response_from_dict = UpdateRule409Response.from_dict(update_rule409_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


