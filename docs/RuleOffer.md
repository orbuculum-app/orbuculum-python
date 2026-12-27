# RuleOffer

One stored outcome of an offer made to the caller from a repeat. Outcomes are append-only. An accepted or declined outcome keeps that exact attribute, field and value out of the caller's repeats; another value for the same attribute stays offerable, and offered excludes nothing.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Id of the stored outcome | 
**attribute_kind** | **str** |  | 
**account_id** | **int** | The account when attribute_kind is account; null otherwise | 
**comment** | **str** | The comment as stored, normalised, when attribute_kind is comment; null otherwise | 
**var_field** | **str** |  | 
**value** | [**RuleOfferValue**](RuleOfferValue.md) |  | 
**outcome** | **str** |  | 
**created_at** | **datetime** |  | 

## Example

```python
from orbuculum_client.models.rule_offer import RuleOffer

# TODO update the JSON string below
json = "{}"
# create an instance of RuleOffer from a JSON string
rule_offer_instance = RuleOffer.from_json(json)
# print the JSON string representation of the object
print(RuleOffer.to_json())

# convert the object into a dict
rule_offer_dict = rule_offer_instance.to_dict()
# create an instance of RuleOffer from a dict
rule_offer_from_dict = RuleOffer.from_dict(rule_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


