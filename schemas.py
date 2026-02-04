from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    end_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None


class ReadTrips(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    end_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    scheduled_time_dt: Optional[Any]=None
    item_type: Optional[str]=None
    address: Optional[str]=None


class ReadItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    scheduled_time_dt: Optional[Any]=None
    item_type: Optional[str]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class TripCollaborators(BaseModel):
    trip_id: int
    user_id: int
    permission_level: Optional[str]=None


class ReadTripCollaborators(BaseModel):
    trip_id: int
    user_id: int
    permission_level: Optional[str]=None
    class Config:
        from_attributes = True


class ItemCosts(BaseModel):
    item_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    is_actual: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadItemCosts(BaseModel):
    item_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    is_actual: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutItemCostsId(BaseModel):
    id: Any = Field(...)
    item_id: Optional[Any]=None
    amount: Optional[Any]=None
    is_actual: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    owner_user_id: Optional[Any]=None
    name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostItineraryItems(BaseModel):
    trip_id: Optional[Any]=None
    name: Optional[str]=None
    scheduled_time_dt: Optional[str]=None
    item_type: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutItineraryItemsId(BaseModel):
    id: Any = Field(...)
    trip_id: Optional[Any]=None
    name: Optional[str]=None
    scheduled_time_dt: Optional[str]=None
    item_type: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostTripCollaborators(BaseModel):
    trip_id: Any = Field(...)
    user_id: Any = Field(...)
    permission_level: Optional[str]=None

    class Config:
        from_attributes = True



class PostItemCosts(BaseModel):
    item_id: Optional[Any]=None
    amount: Optional[Any]=None
    is_actual: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripCollaboratorsTripId(BaseModel):
    trip_id: Any = Field(...)
    user_id: Any = Field(...)
    permission_level: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: Any = Field(...)
    owner_user_id: Optional[Any]=None
    name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteTripCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for delete_trip_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItemCostsIdQueryParams(BaseModel):
    """Query parameter validation for get_item_costs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for get_trip_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItemCostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_item_costs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
