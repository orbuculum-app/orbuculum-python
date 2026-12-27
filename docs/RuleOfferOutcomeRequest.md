# RuleOfferOutcomeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**attribute_kind** | **str** |  | 
**account_id** | **int** | Required, a positive integer, when attribute_kind is account; absent or null otherwise | [optional] 
**comment** | **str** | Required when attribute_kind is comment, non-empty after normalisation; absent or null otherwise | [optional] 
**var_field** | **str** |  | 
**value** | [**RuleOfferOutcomeRequestValue**](RuleOfferOutcomeRequestValue.md) |  | 
**outcome** | **str** |  | 

## Example

```python
from orbuculum_client.models.rule_offer_outcome_request import RuleOfferOutcomeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RuleOfferOutcomeRequest from a JSON string
rule_offer_outcome_request_instance = RuleOfferOutcomeRequest.from_json(json)
# print the JSON string representation of the object
print(RuleOfferOutcomeRequest.to_json())

# convert the object into a dict
rule_offer_outcome_request_dict = rule_offer_outcome_request_instance.to_dict()
# create an instance of RuleOfferOutcomeRequest from a dict
rule_offer_outcome_request_from_dict = RuleOfferOutcomeRequest.from_dict(rule_offer_outcome_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


