# RuleRepeats200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**RuleRepeats200ResponseData**](RuleRepeats200ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.rule_repeats200_response import RuleRepeats200Response

# TODO update the JSON string below
json = "{}"
# create an instance of RuleRepeats200Response from a JSON string
rule_repeats200_response_instance = RuleRepeats200Response.from_json(json)
# print the JSON string representation of the object
print(RuleRepeats200Response.to_json())

# convert the object into a dict
rule_repeats200_response_dict = rule_repeats200_response_instance.to_dict()
# create an instance of RuleRepeats200Response from a dict
rule_repeats200_response_from_dict = RuleRepeats200Response.from_dict(rule_repeats200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


