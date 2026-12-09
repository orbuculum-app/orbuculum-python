# ListRules200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[Rule]**](Rule.md) |  | [optional] 
**total** | **int** | Number of rules matching the status filter and visible to the caller | [optional] 
**page** | **int** |  | [optional] 
**per_page** | **int** |  | [optional] 

## Example

```python
from orbuculum_client.models.list_rules200_response_data import ListRules200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ListRules200ResponseData from a JSON string
list_rules200_response_data_instance = ListRules200ResponseData.from_json(json)
# print the JSON string representation of the object
print(ListRules200ResponseData.to_json())

# convert the object into a dict
list_rules200_response_data_dict = list_rules200_response_data_instance.to_dict()
# create an instance of ListRules200ResponseData from a dict
list_rules200_response_data_from_dict = ListRules200ResponseData.from_dict(list_rules200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


