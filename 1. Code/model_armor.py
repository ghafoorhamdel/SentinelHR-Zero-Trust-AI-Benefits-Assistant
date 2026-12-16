from google.cloud import modelarmor_v1
import config

_client = None

def get_client():
    global _client
    if _client is None:
        _client = modelarmor_v1.ModelArmorClient(
            client_options={"api_endpoint": f"modelarmor.{config.MA_LOCATION}.rep.googleapis.com"}
        )
    return _client

def _template_path() -> str:
    return f"projects/{config.PROJECT_ID}/locations/{config.MA_LOCATION}/templates/{config.MA_TEMPLATE}"

def screen_prompt(text: str):
    client = get_client()
    resp = client.sanitize_user_prompt(
        request={
            "name": _template_path(),
            "user_prompt_data": {"text": text},
        }
    )
    res = resp.sanitization_result
    blocked = res.filter_match_state == modelarmor_v1.FilterMatchState.MATCH_FOUND
    deid_text = text
    if res.filter_results and "sdp" in res.filter_results:
        sdp = res.filter_results["sdp"].sdp_filter_result
        if sdp.deidentify_result and sdp.deidentify_result.data and sdp.deidentify_result.data.text:
            deid_text = sdp.deidentify_result.data.text
    return blocked, deid_text

def screen_response(text: str):
    client = get_client()
    resp = client.sanitize_model_response(
        request={
            "name": _template_path(),
            "model_response_data": {"text": text},
        }
    )
    res = resp.sanitization_result
    blocked = res.filter_match_state == modelarmor_v1.FilterMatchState.MATCH_FOUND
    deid_text = text
    if res.filter_results and "sdp" in res.filter_results:
        sdp = res.filter_results["sdp"].sdp_filter_result
        if sdp.deidentify_result and sdp.deidentify_result.data and sdp.deidentify_result.data.text:
            deid_text = sdp.deidentify_result.data.text
    return blocked, deid_text
