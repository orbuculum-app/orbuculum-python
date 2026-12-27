# RuleOfferOutcome201ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**offer** | [**RuleOffer**](RuleOffer.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.rule_offer_outcome201_response_data import RuleOfferOutcome201ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of RuleOfferOutcome201ResponseData from a JSON string
rule_offer_outcome201_response_data_instance = RuleOfferOutcome201ResponseData.from_json(json)
# print the JSON string representation of the object
print(RuleOfferOutcome201ResponseData.to_json())

# convert the object into a dict
rule_offer_outcome201_response_data_dict = rule_offer_outcome201_response_data_instance.to_dict()
# create an instance of RuleOfferOutcome201ResponseData from a dict
rule_offer_outcome201_response_data_from_dict = RuleOfferOutcome201ResponseData.from_dict(rule_offer_outcome201_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


