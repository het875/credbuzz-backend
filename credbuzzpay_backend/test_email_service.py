"""
Email Service Testing Script
============================
Test all email types in the CredBuzzPay email service.

Usage:
    python test_email_service.py --email your-email@example.com
    python test_email_service.py --email test@example.com --type otp
"""

import os
import sys
import django
import argparse
from typing import List

# Setup Django environment
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'credbuzzpay_backend.settings')
django.setup()

from users_auth.email_service import (
    send_otp_email,
    send_welcome_email,
    send_password_reset_email,
    send_password_reset_confirmation_email,
    send_kyc_pending_reminder_email,
    send_kyc_rejection_email,
    send_kyc_completion_welcome_email,
    send_support_ticket_auto_reply,
    send_maintenance_email,
    send_important_notice_email
)
from users_auth.email_constants import EmailType


class EmailTester:
    """Test all email types"""
    
    def __init__(self, test_email: str):
        self.test_email = test_email
        self.test_name = "Test User"
        self.results = []
    
    def test_otp_email(self):
        """Test OTP email"""
        print("\n📧 Testing OTP Email...")
        result = send_otp_email(
            email=self.test_email,
            otp_code="123456",
            user_name=self.test_name
        )
        self._record_result("OTP Email", result)
        return result
    
    def test_welcome_email(self):
        """Test welcome email"""
        print("\n📧 Testing Welcome Email...")
        result = send_welcome_email(
            email=self.test_email,
            user_name=self.test_name
        )
        self._record_result("Welcome Email", result)
        return result
    
    def test_password_reset_email(self):
        """Test password reset email"""
        print("\n📧 Testing Password Reset Email...")
        result = send_password_reset_email(
            email=self.test_email,
            reset_token="TEST-RESET-TOKEN-12345",
            user_name=self.test_name
        )
        self._record_result("Password Reset Email", result)
        return result
    
    def test_password_reset_confirmation_email(self):
        """Test password reset confirmation email"""
        print("\n📧 Testing Password Reset Confirmation Email...")
        result = send_password_reset_confirmation_email(
            email=self.test_email,
            user_name=self.test_name
        )
        self._record_result("Password Reset Confirmation Email", result)
        return result
    
    def test_kyc_pending_reminder_email(self):
        """Test KYC pending reminder email"""
        print("\n📧 Testing KYC Pending Reminder Email...")
        result = send_kyc_pending_reminder_email(
            email=self.test_email,
            user_name=self.test_name,
            current_step=3,
            total_steps=7
        )
        self._record_result("KYC Pending Reminder Email", result)
        return result
    
    def test_kyc_rejection_email(self):
        """Test KYC rejection email"""
        print("\n📧 Testing KYC Rejection Email...")
        result = send_kyc_rejection_email(
            email=self.test_email,
            user_name=self.test_name,
            rejection_reason="Document quality is not clear. Please upload a clearer image.",
            rejected_by="Admin Test"
        )
        self._record_result("KYC Rejection Email", result)
        return result
    
    def test_kyc_completion_welcome_email(self):
        """Test KYC completion welcome email"""
        print("\n📧 Testing KYC Completion Welcome Email...")
        result = send_kyc_completion_welcome_email(
            email=self.test_email,
            user_name=self.test_name
        )
        self._record_result("KYC Completion Welcome Email", result)
        return result
    
    def test_support_ticket_auto_reply(self):
        """Test support ticket auto-reply email"""
        print("\n📧 Testing Support Ticket Auto-Reply Email...")
        result = send_support_ticket_auto_reply(
            email=self.test_email,
            user_name=self.test_name,
            ticket_id="TKT-12345",
            ticket_subject="Payment Issue"
        )
        self._record_result("Support Ticket Auto-Reply Email", result)
        return result
    
    def test_maintenance_email(self):
        """Test maintenance email"""
        print("\n📧 Testing Maintenance Email...")
        results = send_maintenance_email(
            recipient_emails=[self.test_email],
            affected_service="Payment Processing",
            maintenance_start="2026-01-15 02:00 AM UTC",
            maintenance_end="2026-01-15 04:00 AM UTC",
            description="Upgrading payment gateway infrastructure for better performance"
        )
        success = len(results['sent']) > 0
        self._record_result("Maintenance Email", success)
        return success
    
    def test_important_notice_email(self):
        """Test important notice email"""
        print("\n📧 Testing Important Notice Email...")
        results = send_important_notice_email(
            recipient_emails=[self.test_email],
            notice_title="Updated Terms of Service",
            notice_message="We have updated our Terms of Service. Please review the changes at your earliest convenience.",
            action_required=True,
            action_url="https://credbuzzpay.com/terms"
        )
        success = len(results['sent']) > 0
        self._record_result("Important Notice Email", success)
        return success
    
    def _record_result(self, test_name: str, result: bool):
        """Record test result"""
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")
        self.results.append({
            'test': test_name,
            'passed': result
        })
    
    def run_all_tests(self):
        """Run all email tests"""
        print(f"\n{'='*60}")
        print(f"📧 EMAIL SERVICE TEST SUITE")
        print(f"{'='*60}")
        print(f"Testing email: {self.test_email}")
        print(f"{'='*60}")
        
        # Run all tests
        self.test_otp_email()
        self.test_welcome_email()
        self.test_password_reset_email()
        self.test_password_reset_confirmation_email()
        self.test_kyc_pending_reminder_email()
        self.test_kyc_rejection_email()
        self.test_kyc_completion_welcome_email()
        self.test_support_ticket_auto_reply()
        self.test_maintenance_email()
        self.test_important_notice_email()
        
        # Print summary
        self.print_summary()
    
    def run_specific_test(self, email_type: str):
        """Run a specific email test"""
        print(f"\n{'='*60}")
        print(f"📧 TESTING SPECIFIC EMAIL TYPE: {email_type.upper()}")
        print(f"{'='*60}")
        print(f"Testing email: {self.test_email}")
        print(f"{'='*60}")
        
        test_map = {
            'otp': self.test_otp_email,
            'welcome': self.test_welcome_email,
            'password_reset': self.test_password_reset_email,
            'password_reset_confirmation': self.test_password_reset_confirmation_email,
            'kyc_reminder': self.test_kyc_pending_reminder_email,
            'kyc_rejection': self.test_kyc_rejection_email,
            'kyc_completion': self.test_kyc_completion_welcome_email,
            'support_ticket': self.test_support_ticket_auto_reply,
            'maintenance': self.test_maintenance_email,
            'important_notice': self.test_important_notice_email
        }
        
        if email_type in test_map:
            test_map[email_type]()
            self.print_summary()
        else:
            print(f"\n❌ Unknown email type: {email_type}")
            print(f"Available types: {', '.join(test_map.keys())}")
    
    def print_summary(self):
        """Print test summary"""
        print(f"\n{'='*60}")
        print("📊 TEST SUMMARY")
        print(f"{'='*60}")
        
        total = len(self.results)
        passed = sum(1 for r in self.results if r['passed'])
        failed = total - passed
        
        print(f"\nTotal Tests: {total}")
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"Success Rate: {(passed/total*100):.1f}%")
        
        if failed > 0:
            print("\n⚠️  Failed Tests:")
            for result in self.results:
                if not result['passed']:
                    print(f"  - {result['test']}")
        
        print(f"\n{'='*60}")
        print("📧 Check your inbox for test emails!")
        print(f"{'='*60}\n")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Test CredBuzzPay Email Service',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Test all email types
  python test_email_service.py --email test@example.com
  
  # Test specific email type
  python test_email_service.py --email test@example.com --type otp
  python test_email_service.py --email test@example.com --type kyc_completion
  
Available email types:
  - otp
  - welcome
  - password_reset
  - password_reset_confirmation
  - kyc_reminder
  - kyc_rejection
  - kyc_completion
  - support_ticket
  - maintenance
  - important_notice
        """
    )
    
    parser.add_argument(
        '--email',
        type=str,
        required=True,
        help='Email address to send test emails to'
    )
    
    parser.add_argument(
        '--type',
        type=str,
        default=None,
        help='Specific email type to test (default: test all)'
    )
    
    args = parser.parse_args()
    
    # Create tester instance
    tester = EmailTester(args.email)
    
    # Run tests
    if args.type:
        tester.run_specific_test(args.type)
    else:
        tester.run_all_tests()


if __name__ == '__main__':
    main()
