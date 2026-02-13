from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
import json

class UploadYamlTests(TestCase):
    def test_upload_yaml_success(self):
        url = reverse('upload_yaml')
        yaml_content = b"""
title: Test Project
description: A test description
keywords:
  - test
  - green
Computing:
  Embodied:
    Carbon footprint:
      Value (in gCO2e): 100
      Source and method: Test Method
"""
        uploaded_file = SimpleUploadedFile("test.yaml", yaml_content, content_type="text/yaml")
        
        response = self.client.post(url, {'file': uploaded_file})
        self.assertEqual(response.status_code, 200)
        
        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['data']['title'], 'Test Project')
        self.assertEqual(data['data']['carbon_footprint'], 100)

    def test_upload_invalid_file(self):
        url = reverse('upload_yaml')
        file = SimpleUploadedFile("test.txt", b"content", content_type="text/plain")
        response = self.client.post(url, {'file': file})
        self.assertEqual(response.status_code, 400)
