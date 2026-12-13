# RefundCandidatesResponse

Earlier expense postings (to a cost account) that a refund may return, ordered by raw_score, highest first (ties: later date, then higher transaction_id), at most limit of them. Candidates below the minimum score are not returned, so an empty list means no purchase qualified.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** | HTTP status code | 
**data** | [**RefundCandidatesResponseData**](RefundCandidatesResponseData.md) |  | 

## Example

```python
from orbuculum_client.models.refund_candidates_response import RefundCandidatesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of RefundCandidatesResponse from a JSON string
refund_candidates_response_instance = RefundCandidatesResponse.from_json(json)
# print the JSON string representation of the object
print(RefundCandidatesResponse.to_json())

# convert the object into a dict
refund_candidates_response_dict = refund_candidates_response_instance.to_dict()
# create an instance of RefundCandidatesResponse from a dict
refund_candidates_response_from_dict = RefundCandidatesResponse.from_dict(refund_candidates_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


