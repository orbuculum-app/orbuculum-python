# SelectRules200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**SelectRules200ResponseData**](SelectRules200ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.select_rules200_response import SelectRules200Response

# TODO update the JSON string below
json = "{}"
# create an instance of SelectRules200Response from a JSON string
select_rules200_response_instance = SelectRules200Response.from_json(json)
# print the JSON string representation of the object
print(SelectRules200Response.to_json())

# convert the object into a dict
select_rules200_response_dict = select_rules200_response_instance.to_dict()
# create an instance of SelectRules200Response from a dict
select_rules200_response_from_dict = SelectRules200Response.from_dict(select_rules200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


