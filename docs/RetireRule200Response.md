# RetireRule200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**RetireRule200ResponseData**](RetireRule200ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.retire_rule200_response import RetireRule200Response

# TODO update the JSON string below
json = "{}"
# create an instance of RetireRule200Response from a JSON string
retire_rule200_response_instance = RetireRule200Response.from_json(json)
# print the JSON string representation of the object
print(RetireRule200Response.to_json())

# convert the object into a dict
retire_rule200_response_dict = retire_rule200_response_instance.to_dict()
# create an instance of RetireRule200Response from a dict
retire_rule200_response_from_dict = RetireRule200Response.from_dict(retire_rule200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


