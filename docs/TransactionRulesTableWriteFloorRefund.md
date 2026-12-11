# TransactionRulesTableWriteFloorRefund

BE-468: a posting with is_refund = true from an account of the floor class `sender` to an account of one of the slot classes `receiver_slot_classes` is exempt from the rule ids in `lifts`; is_refund = true on any other pair is refused with rule id `rule`

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sender** | **str** | A write_floor class name | 
**receiver_slot_classes** | **List[str]** | slot_classes names | 
**lifts** | **List[str]** | Rule ids lifted for a refund on its pair | 
**rule** | **str** | Rule id of a refusal of the flag on another pair | 

## Example

```python
from orbuculum_client.models.transaction_rules_table_write_floor_refund import TransactionRulesTableWriteFloorRefund

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionRulesTableWriteFloorRefund from a JSON string
transaction_rules_table_write_floor_refund_instance = TransactionRulesTableWriteFloorRefund.from_json(json)
# print the JSON string representation of the object
print(TransactionRulesTableWriteFloorRefund.to_json())

# convert the object into a dict
transaction_rules_table_write_floor_refund_dict = transaction_rules_table_write_floor_refund_instance.to_dict()
# create an instance of TransactionRulesTableWriteFloorRefund from a dict
transaction_rules_table_write_floor_refund_from_dict = TransactionRulesTableWriteFloorRefund.from_dict(transaction_rules_table_write_floor_refund_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


