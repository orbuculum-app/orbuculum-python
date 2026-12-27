# RuleOfferCounts200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | The workspace read; null for the total | 
**offered** | **int** |  | 
**accepted** | **int** |  | 
**declined** | **int** |  | 

## Example

```python
from orbuculum_client.models.rule_offer_counts200_response_data import RuleOfferCounts200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of RuleOfferCounts200ResponseData from a JSON string
rule_offer_counts200_response_data_instance = RuleOfferCounts200ResponseData.from_json(json)
# print the JSON string representation of the object
print(RuleOfferCounts200ResponseData.to_json())

# convert the object into a dict
rule_offer_counts200_response_data_dict = rule_offer_counts200_response_data_instance.to_dict()
# create an instance of RuleOfferCounts200ResponseData from a dict
rule_offer_counts200_response_data_from_dict = RuleOfferCounts200ResponseData.from_dict(rule_offer_counts200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


