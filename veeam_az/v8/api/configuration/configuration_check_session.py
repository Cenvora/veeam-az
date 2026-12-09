from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_log import CheckLog
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_404 import ProblemDetails404
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v8/configuration/checkSession",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404 | None:
    if response.status_code == 200:
        response_200 = CheckLog.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails401.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ProblemDetails404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404]:
    """Get Configuration Check Results

     The HTTP GET request ot the `/configuration/checkSession` endpoint retrieves results of the
    configuration check operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404 | None:
    """Get Configuration Check Results

     The HTTP GET request ot the `/configuration/checkSession` endpoint retrieves results of the
    configuration check operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404]:
    """Get Configuration Check Results

     The HTTP GET request ot the `/configuration/checkSession` endpoint retrieves results of the
    configuration check operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404 | None:
    """Get Configuration Check Results

     The HTTP GET request ot the `/configuration/checkSession` endpoint retrieves results of the
    configuration check operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckLog | ProblemDetails400 | ProblemDetails401 | ProblemDetails404
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
