"""
Page interfaces following Interface Segregation Principle
Each interface defines specific behavior for different page types
"""
from abc import ABC, abstractmethod


class AuthenticationPageInterface(ABC):
    """Interface for authentication-related pages"""
    
    @abstractmethod
    def is_login_form_visible(self) -> bool:
        """Check if login form is visible"""
        pass
    
    @abstractmethod
    def is_signup_form_visible(self) -> bool:
        """Check if signup form is visible"""
        pass


class NavigationPageInterface(ABC):
    """Interface for pages with navigation elements"""
    
    @abstractmethod
    def navigate_to_home(self) -> None:
        """Navigate to home page"""
        pass
    
    @abstractmethod
    def navigate_to_login(self) -> None:
        """Navigate to login page"""
        pass
    
    @abstractmethod
    def navigate_to_signup(self) -> None:
        """Navigate to signup page"""
        pass


class FormPageInterface(ABC):
    """Interface for pages with forms"""
    
    @abstractmethod
    def fill_form_field(self, field_name: str, value: str) -> None:
        """Fill specific form field"""
        pass
    
    @abstractmethod
    def submit_form(self) -> None:
        """Submit the form"""
        pass
    
    @abstractmethod
    def clear_form(self) -> None:
        """Clear all form fields"""
        pass
