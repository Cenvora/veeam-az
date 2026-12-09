from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_403 import ProblemDetails403
from ...models.problem_details_404 import ProblemDetails404
from ...types import Response


def _get_kwargs(
    flr_session_id: UUID,
    search_task_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v8/flr/{flr_session_id}/search/{search_task_id}/nextPage".format(
            flr_session_id=quote(str(flr_session_id), safe=""),
            search_task_id=quote(str(search_task_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    Any
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | None
):
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = ProblemDetails400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ProblemDetails403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    Any | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    flr_session_id: UUID,
    search_task_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404
]:
    """Continue Search Task

     The HTTP POST request to the `/api/v8/flr/{flrSessionId}/search/{searchTaskId}/nextPage` endpoint
    allows you to continue the search task with the specified ID.<br> <div
    class="note"><strong>NOTE</strong> <br>To view the results of the continued search, send the HTTP
    GET request to the [Get Search
    Results](#tag/LicenseAgreement/operation/FlrSession_SearchTaskGetResults) endpoint.</div>

    Args:
        flr_session_id (UUID):
        search_task_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404]
    """

    kwargs = _get_kwargs(
        flr_session_id=flr_session_id,
        search_task_id=search_task_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    flr_session_id: UUID,
    search_task_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | None
):
    """Continue Search Task

     The HTTP POST request to the `/api/v8/flr/{flrSessionId}/search/{searchTaskId}/nextPage` endpoint
    allows you to continue the search task with the specified ID.<br> <div
    class="note"><strong>NOTE</strong> <br>To view the results of the continued search, send the HTTP
    GET request to the [Get Search
    Results](#tag/LicenseAgreement/operation/FlrSession_SearchTaskGetResults) endpoint.</div>

    Args:
        flr_session_id (UUID):
        search_task_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404
    """

    return sync_detailed(
        flr_session_id=flr_session_id,
        search_task_id=search_task_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    flr_session_id: UUID,
    search_task_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404
]:
    """Continue Search Task

     The HTTP POST request to the `/api/v8/flr/{flrSessionId}/search/{searchTaskId}/nextPage` endpoint
    allows you to continue the search task with the specified ID.<br> <div
    class="note"><strong>NOTE</strong> <br>To view the results of the continued search, send the HTTP
    GET request to the [Get Search
    Results](#tag/LicenseAgreement/operation/FlrSession_SearchTaskGetResults) endpoint.</div>

    Args:
        flr_session_id (UUID):
        search_task_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404]
    """

    kwargs = _get_kwargs(
        flr_session_id=flr_session_id,
        search_task_id=search_task_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    flr_session_id: UUID,
    search_task_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | None
):
    """Continue Search Task

     The HTTP POST request to the `/api/v8/flr/{flrSessionId}/search/{searchTaskId}/nextPage` endpoint
    allows you to continue the search task with the specified ID.<br> <div
    class="note"><strong>NOTE</strong> <br>To view the results of the continued search, send the HTTP
    GET request to the [Get Search
    Results](#tag/LicenseAgreement/operation/FlrSession_SearchTaskGetResults) endpoint.</div>

    Args:
        flr_session_id (UUID):
        search_task_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404
    """

    return (
        await asyncio_detailed(
            flr_session_id=flr_session_id,
            search_task_id=search_task_id,
            client=client,
        )
    ).parsed
