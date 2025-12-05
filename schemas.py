from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_driver: Optional[int]=None
    rating: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_driver: Optional[int]=None
    rating: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    owner_id: Optional[int]=None
    license_plate: Optional[str]=None
    car_type: Optional[str]=None
    capacity: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadVehicles(BaseModel):
    owner_id: Optional[int]=None
    license_plate: Optional[str]=None
    car_type: Optional[str]=None
    capacity: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RideGroups(BaseModel):
    driver_id: Optional[int]=None
    name: Optional[str]=None
    theme: Optional[str]=None
    is_recurring: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadRideGroups(BaseModel):
    driver_id: Optional[int]=None
    name: Optional[str]=None
    theme: Optional[str]=None
    is_recurring: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GroupMemberships(BaseModel):
    user_id: int
    group_id: int
    pickup_location: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGroupMemberships(BaseModel):
    user_id: int
    group_id: int
    pickup_location: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Rides(BaseModel):
    driver_id: Optional[int]=None
    group_id: Optional[int]=None
    status: Optional[str]=None
    scheduled_start_dt: Optional[Any]=None
    fare_total: Optional[float]=None


class ReadRides(BaseModel):
    driver_id: Optional[int]=None
    group_id: Optional[int]=None
    status: Optional[str]=None
    scheduled_start_dt: Optional[Any]=None
    fare_total: Optional[float]=None
    class Config:
        from_attributes = True




class PutRideGroupsId(BaseModel):
    id: int = Field(...)
    driver_id: Optional[int]=None
    name: Optional[str]=None
    theme: Optional[str]=None
    is_recurring: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRides(BaseModel):
    driver_id: Optional[int]=None
    group_id: Optional[int]=None
    status: Optional[str]=None
    scheduled_start_dt: Optional[str]=None
    fare_total: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRideGroups(BaseModel):
    driver_id: Optional[int]=None
    name: Optional[str]=None
    theme: Optional[str]=None
    is_recurring: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    owner_id: Optional[int]=None
    license_plate: Optional[str]=None
    car_type: Optional[str]=None
    capacity: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    license_plate: Optional[str]=None
    car_type: Optional[str]=None
    capacity: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupMembershipsUserId(BaseModel):
    user_id: int = Field(...)
    group_id: int = Field(...)
    pickup_location: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroupMemberships(BaseModel):
    user_id: int = Field(...)
    group_id: int = Field(...)
    pickup_location: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_driver: Optional[int]=None
    rating: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_driver: Optional[int]=None
    rating: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRidesId(BaseModel):
    id: int = Field(...)
    driver_id: Optional[int]=None
    group_id: Optional[int]=None
    status: Optional[str]=None
    scheduled_start_dt: Optional[str]=None
    fare_total: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRidesIdQueryParams(BaseModel):
    """Query parameter validation for get_rides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroupMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_group_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteGroupMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_group_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetRideGroupsIdQueryParams(BaseModel):
    """Query parameter validation for get_ride_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRidesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRideGroupsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ride_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
