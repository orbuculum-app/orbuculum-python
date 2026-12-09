# SelectRules200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rules** | [**List[Rule]**](Rule.md) | Applicable active rules, ascending id; each carries &#x60;conflict&#x60; (BE-456) | [optional] 
**conflicts** | [**List[SelectRules200ResponseDataConflictsInner]**](SelectRules200ResponseDataConflictsInner.md) | Drafts conflicting with a returned rule, by rule_id then conflicting_rule_id | [optional] 

## Example

```python
from orbuculum_client.models.select_rules200_response_data import SelectRules200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of SelectRules200ResponseData from a JSON string
select_rules200_response_data_instance = SelectRules200ResponseData.from_json(json)
# print the JSON string representation of the object
print(SelectRules200ResponseData.to_json())

# convert the object into a dict
select_rules200_response_data_dict = select_rules200_response_data_instance.to_dict()
# create an instance of SelectRules200ResponseData from a dict
select_rules200_response_data_from_dict = SelectRules200ResponseData.from_dict(select_rules200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


