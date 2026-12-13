# RefundCandidatesResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**candidates** | [**List[RefundCandidatesResponseDataCandidatesInner]**](RefundCandidatesResponseDataCandidatesInner.md) |  | 
**total_count** | **int** | How many candidates matched (after the score threshold and cost_account_id) before limit cut the list; larger than the list&#39;s length when the client got a slice | 

## Example

```python
from orbuculum_client.models.refund_candidates_response_data import RefundCandidatesResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of RefundCandidatesResponseData from a JSON string
refund_candidates_response_data_instance = RefundCandidatesResponseData.from_json(json)
# print the JSON string representation of the object
print(RefundCandidatesResponseData.to_json())

# convert the object into a dict
refund_candidates_response_data_dict = refund_candidates_response_data_instance.to_dict()
# create an instance of RefundCandidatesResponseData from a dict
refund_candidates_response_data_from_dict = RefundCandidatesResponseData.from_dict(refund_candidates_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


