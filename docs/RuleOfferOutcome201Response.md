# RuleOfferOutcome201Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**RuleOfferOutcome201ResponseData**](RuleOfferOutcome201ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.rule_offer_outcome201_response import RuleOfferOutcome201Response

# TODO update the JSON string below
json = "{}"
# create an instance of RuleOfferOutcome201Response from a JSON string
rule_offer_outcome201_response_instance = RuleOfferOutcome201Response.from_json(json)
# print the JSON string representation of the object
print(RuleOfferOutcome201Response.to_json())

# convert the object into a dict
rule_offer_outcome201_response_dict = rule_offer_outcome201_response_instance.to_dict()
# create an instance of RuleOfferOutcome201Response from a dict
rule_offer_outcome201_response_from_dict = RuleOfferOutcome201Response.from_dict(rule_offer_outcome201_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


