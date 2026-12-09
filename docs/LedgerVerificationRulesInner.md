# LedgerVerificationRulesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule_id** | **int** |  | 
**rule_version** | **int** |  | 
**transaction_id** | **int** |  | 
**outcome** | **str** |  | 

## Example

```python
from orbuculum_client.models.ledger_verification_rules_inner import LedgerVerificationRulesInner

# TODO update the JSON string below
json = "{}"
# create an instance of LedgerVerificationRulesInner from a JSON string
ledger_verification_rules_inner_instance = LedgerVerificationRulesInner.from_json(json)
# print the JSON string representation of the object
print(LedgerVerificationRulesInner.to_json())

# convert the object into a dict
ledger_verification_rules_inner_dict = ledger_verification_rules_inner_instance.to_dict()
# create an instance of LedgerVerificationRulesInner from a dict
ledger_verification_rules_inner_from_dict = LedgerVerificationRulesInner.from_dict(ledger_verification_rules_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


