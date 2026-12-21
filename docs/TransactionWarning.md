# TransactionWarning

A non-blocking warning on a successful transaction write.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The kind of warning: closes_reconciliation_gap, an income or expense posting written outside a reconciliation change set that closes, fully or partly, the open difference of the first balance assertion after it on its account | 
**message** | **str** | A fixed text: look for the real cause of the difference first; post a correcting income or expense only as the last resort | 
**account_id** | **int** | The account whose assertion&#39;s difference the posting closes | 
**assertion_note_id** | **int** | The first balance assertion note after the posting on that account | 
**difference_before** | **str** | The assertion&#39;s open difference before this posting (asserted minus running balance) | 
**difference_after** | **str** | The difference this posting leaves on the assertion; 0 when it closes it fully | 

## Example

```python
from orbuculum_client.models.transaction_warning import TransactionWarning

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionWarning from a JSON string
transaction_warning_instance = TransactionWarning.from_json(json)
# print the JSON string representation of the object
print(TransactionWarning.to_json())

# convert the object into a dict
transaction_warning_dict = transaction_warning_instance.to_dict()
# create an instance of TransactionWarning from a dict
transaction_warning_from_dict = TransactionWarning.from_dict(transaction_warning_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


