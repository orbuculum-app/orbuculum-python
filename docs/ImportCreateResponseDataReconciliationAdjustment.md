# ImportCreateResponseDataReconciliationAdjustment

The «Unreconciled difference» adjustment that carries this statement's closing-balance difference after the import, posted outside the caller's change set. Null when the statement asserts no closing balance (a typed one sent without assert_closing_balance is only compared, see closing_balance_comparison), closes to the cent, the adjustment is withheld (unposted statement rows, an income or expense account), or the role may not see this account's balance.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **int** |  | 
**amount** | **str** | Signed difference at the account currency&#39;s precision: the closing balance minus the book balance. Positive is posted into the account, negative out of it. | 
**currency_code** | **str** |  | 

## Example

```python
from orbuculum_client.models.import_create_response_data_reconciliation_adjustment import ImportCreateResponseDataReconciliationAdjustment

# TODO update the JSON string below
json = "{}"
# create an instance of ImportCreateResponseDataReconciliationAdjustment from a JSON string
import_create_response_data_reconciliation_adjustment_instance = ImportCreateResponseDataReconciliationAdjustment.from_json(json)
# print the JSON string representation of the object
print(ImportCreateResponseDataReconciliationAdjustment.to_json())

# convert the object into a dict
import_create_response_data_reconciliation_adjustment_dict = import_create_response_data_reconciliation_adjustment_instance.to_dict()
# create an instance of ImportCreateResponseDataReconciliationAdjustment from a dict
import_create_response_data_reconciliation_adjustment_from_dict = ImportCreateResponseDataReconciliationAdjustment.from_dict(import_create_response_data_reconciliation_adjustment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


