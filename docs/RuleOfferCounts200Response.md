# RuleOfferCounts200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**RuleOfferCounts200ResponseData**](RuleOfferCounts200ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.rule_offer_counts200_response import RuleOfferCounts200Response

# TODO update the JSON string below
json = "{}"
# create an instance of RuleOfferCounts200Response from a JSON string
rule_offer_counts200_response_instance = RuleOfferCounts200Response.from_json(json)
# print the JSON string representation of the object
print(RuleOfferCounts200Response.to_json())

# convert the object into a dict
rule_offer_counts200_response_dict = rule_offer_counts200_response_instance.to_dict()
# create an instance of RuleOfferCounts200Response from a dict
rule_offer_counts200_response_from_dict = RuleOfferCounts200Response.from_dict(rule_offer_counts200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


