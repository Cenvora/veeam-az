from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.new_vm_protection_policy_from_client import (
    NewVmProtectionPolicyFromClient,
)
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_403 import ProblemDetails403
from ...models.problem_details_415 import ProblemDetails415
from ...models.vm_protection_policy import VmProtectionPolicy
from ...types import Response


def _get_kwargs(
    *,
    body: NewVmProtectionPolicyFromClient,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v9/policy/slaBased/virtualMachines",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | VmProtectionPolicy
    | None
):
    if response.status_code == 201:
        response_201 = VmProtectionPolicy.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ProblemDetails400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ProblemDetails403.from_dict(response.json())

        return response_403

    if response.status_code == 415:
        response_415 = ProblemDetails415.from_dict(response.json())

        return response_415

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | VmProtectionPolicy
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NewVmProtectionPolicyFromClient,
) -> Response[
    ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | VmProtectionPolicy
]:
    """Create SLA-Based Backup Policy

     The HTTP POST request to the `/policy/slaBased/virtualMachines` endpoint creates a new SLA-based
    backup policy.

    Args:
        body (NewVmProtectionPolicyFromClient):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415 | VmProtectionPolicy]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: NewVmProtectionPolicyFromClient,
) -> (
    ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | VmProtectionPolicy
    | None
):
    """Create SLA-Based Backup Policy

     The HTTP POST request to the `/policy/slaBased/virtualMachines` endpoint creates a new SLA-based
    backup policy.

    Args:
        body (NewVmProtectionPolicyFromClient):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415 | VmProtectionPolicy
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NewVmProtectionPolicyFromClient,
) -> Response[
    ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | VmProtectionPolicy
]:
    """Create SLA-Based Backup Policy

     The HTTP POST request to the `/policy/slaBased/virtualMachines` endpoint creates a new SLA-based
    backup policy.

    Args:
        body (NewVmProtectionPolicyFromClient):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415 | VmProtectionPolicy]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NewVmProtectionPolicyFromClient,
) -> (
    ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | VmProtectionPolicy
    | None
):
    """Create SLA-Based Backup Policy

     The HTTP POST request to the `/policy/slaBased/virtualMachines` endpoint creates a new SLA-based
    backup policy.

    Args:
        body (NewVmProtectionPolicyFromClient):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415 | VmProtectionPolicy
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
