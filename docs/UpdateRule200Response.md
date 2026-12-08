# UpdateRule200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**UpdateRule200ResponseData**](UpdateRule200ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.update_rule200_response import UpdateRule200Response

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRule200Response from a JSON string
update_rule200_response_instance = UpdateRule200Response.from_json(json)
# print the JSON string representation of the object
print(UpdateRule200Response.to_json())

# convert the object into a dict
update_rule200_response_dict = update_rule200_response_instance.to_dict()
# create an instance of UpdateRule200Response from a dict
update_rule200_response_from_dict = UpdateRule200Response.from_dict(update_rule200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


