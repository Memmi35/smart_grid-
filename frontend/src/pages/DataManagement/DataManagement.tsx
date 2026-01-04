import { Typography, Box, Card, CardContent } from '@mui/material';

export default function DataManagement() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom fontWeight="bold">
        Data Management
      </Typography>
      <Card>
        <CardContent>
          <Typography variant="body1">
            Data upload, quality metrics, preprocessing status, and validation checks.
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}
