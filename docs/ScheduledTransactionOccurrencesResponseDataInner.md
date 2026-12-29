# ScheduledTransactionOccurrencesResponseDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**scheduled_transaction_id** | **int** | The scheduled transaction (series) ID | 
**occurrences** | [**List[ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner]**](ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner.md) | The series&#39; latest occurrences planned at or before now, newest planned first, at most limit; empty when none is planned yet. | 

## Example

```python
from orbuculum_client.models.scheduled_transaction_occurrences_response_data_inner import ScheduledTransactionOccurrencesResponseDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ScheduledTransactionOccurrencesResponseDataInner from a JSON string
scheduled_transaction_occurrences_response_data_inner_instance = ScheduledTransactionOccurrencesResponseDataInner.from_json(json)
# print the JSON string representation of the object
print(ScheduledTransactionOccurrencesResponseDataInner.to_json())

# convert the object into a dict
scheduled_transaction_occurrences_response_data_inner_dict = scheduled_transaction_occurrences_response_data_inner_instance.to_dict()
# create an instance of ScheduledTransactionOccurrencesResponseDataInner from a dict
scheduled_transaction_occurrences_response_data_inner_from_dict = ScheduledTransactionOccurrencesResponseDataInner.from_dict(scheduled_transaction_occurrences_response_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


